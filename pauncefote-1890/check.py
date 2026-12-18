"""Compare the grouping of the telegrams. Only --shuffle needs NumPy."""

import argparse
from collections import Counter
from functools import reduce
from itertools import combinations, product
from math import gcd
from pathlib import Path

TABLES = Path(__file__).resolve().parent / "tables"
MAIN = "ABCDE"


def read_wire(wire, mode):
    raw = (TABLES / f"{mode}-{wire}.txt").read_text(encoding="ascii")
    return "".join(raw.split())


def load(mode="mask"):
    return {wire: read_wire(wire, mode) for wire in MAIN}


def cut(text, width, shift=0):
    """Keep whole units only. Positions count from the left after the offset."""
    return [text[i:i + width] for i in range(shift, len(text) - width + 1, width)]


def count(text, width, shift=0):
    return Counter(t for t in cut(text, width, shift) if t.isdigit())


def score(a, b):
    """Count pairs of occurrences. A repeated unit may contribute several pairs."""
    return sum(n * b[value] for value, n in a.items())


def common_offsets(numbers, width):
    scores = []
    for offset in range(width):
        ref = Counter()
        for wire in MAIN[1:]:
            ref.update(count(numbers[wire], width, offset))
        scores.append(score(count(numbers["A"], width, offset), ref))
    return scores


def ranked_starts(numbers, wires):
    """Enumerate all four-digit starting offsets independently for each wire."""
    hist = {k: [count(numbers[k], 4, s) for s in range(4)] for k in wires}
    ranked = []
    for offsets in product(range(4), repeat=len(wires)):
        chosen = (hist[k][s] for k, s in zip(wires, offsets))
        total = sum(score(x, y) for x, y in combinations(chosen, 2))
        ranked.append((total, offsets))
    return sorted(ranked, reverse=True)


def analyze(numbers):
    lengths = [len(t) for t in numbers.values()]
    print("Lengths", lengths, "GCD", reduce(gcd, lengths))
    print("A vs B-E, cross-message equal pairs by group size and common offset")
    for width in range(2, 8):
        print(width, common_offsets(numbers, width))
    ranked = ranked_starts(numbers, MAIN)
    print(len(ranked), "alignments. Top two", ranked[:2])
    for pos, value in enumerate(cut(numbers["A"], 4), 1):
        if value.isdigit():
            same = [f"{k}{i}" for k in MAIN[1:]
                    for i, unit in enumerate(cut(numbers[k], 4), 1) if unit == value]
            if same:
                print(f"{pos:2d}  {value} ", " ".join(same))
    return ranked


def leave_one_out(numbers, missing):
    use = MAIN.replace(missing, "")
    ranked = ranked_starts(numbers, use)
    best = ranked[0][1]
    ref = Counter()
    for wire, shift in zip(use, best):
        ref.update(count(numbers[wire], 4, shift))
    held = [score(count(numbers[missing], 4, s), ref) for s in range(4)]
    return use, best, ranked[0][0], ranked[1][0], held


def omitted(numbers):
    print("Omitted | best training alignment | score / runner-up | held-out scores for starts 0..3")
    for missing in MAIN:
        print(missing, *leave_one_out(numbers, missing))


def older():
    print("Alternative readings of April unit 25 in the supplementary comparisons")
    for k in "HI":
        units = cut(read_wire(k, "scan"), 4)
        for value in ("3767", "8767"):
            print(k, value, [i for i, t in enumerate(units, 1) if t == value])


def shuffle(numbers, n=1_000_000):
    """Shuffle whole written blocks in A. Leave the other four messages in place."""
    import numpy as np

    lead = [int(d) if d.isdigit() else 10 for d in numbers["A"]]
    groups = np.array(lead, dtype=np.int32).reshape(-1, 5)
    # Base eleven keeps every group containing a question mark out of the count.
    ref = np.zeros(11**4, dtype=np.int32)
    for k in MAIN[1:]:
        for value, freq in count(numbers[k], 4).items():
            ref[int(value, 11)] += freq
    weights = np.array([11**3, 11**2, 11, 1], dtype=np.int32)

    def pairs(rows, off=0):
        width = (rows.shape[1] - off) // 4
        units = rows[:, off:off + 4 * width].reshape(-1, width, 4)
        return ref[units @ weights].sum(axis=-1)

    actual = pairs(groups.reshape(1, 120))[0]
    print("Pairs for original order", actual)
    rng = np.random.default_rng(18900413)
    fixed = any_start = ends = total = 0
    for i in range(0, n, 5000):
        size = min(n - i, 5000)
        permutations = np.argsort(rng.random((size, 24)), axis=1)
        rows = groups[permutations].reshape(size, 120)
        values = pairs(rows)
        fixed += int((values >= actual).sum())
        total += int(values.sum())
        best = np.maximum.reduce([values] + [pairs(rows, s) for s in (1, 2, 3)])
        any_start += int((best >= actual).sum())

        # A second experiment leaves the first and last five-digit blocks intact.
        permutations = np.argsort(rng.random((size, 22)), axis=1) + 1
        rows[:, 5:-5] = groups[permutations].reshape(size, 110)
        rows[:, :5] = groups[0]
        rows[:, -5:] = groups[-1]
        ends += int((pairs(rows) >= actual).sum())

    print("Trials per shuffle", n, "Mean pairs at phase zero", total / n)
    print("Ties or better at phase zero", fixed, "at best of four phases", any_start,
          "phase zero preserving ends", ends)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shuffle", action="store_true", help="Run the seeded shuffle experiment")
    opts = parser.parse_args()
    for mode in ("mask", "scan"):
        print("\nMode", mode)
        numbers = load(mode)
        analyze(numbers)
        omitted(numbers)
        if opts.shuffle:
            shuffle(numbers)
    older()


if __name__ == "__main__":
    main()
