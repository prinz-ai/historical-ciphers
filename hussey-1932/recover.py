"""Recover the substitution from R29.txt and five-letter strings in Bentley.

Requires Python 3.9+ with no additional packages for the bundled vocabulary.
Optionally pass the 1921 PDF to derive the vocabulary with PyMuPDF 1.26.6.
No English definitions, expected key, presumed indicator or date enter the search.
"""
from collections import defaultdict
from functools import lru_cache
from hashlib import sha256
from itertools import permutations
from pathlib import Path
import re
from string import ascii_uppercase as AZ
import sys


HERE = Path(__file__).resolve().parent
PDF_HASH = "b302cbc9b073d0684a454adf2536f23c85d384ca13f2c861f3dcef9a17ff3d26"
LIST_HASH = "053e0eafe808b096f516fb89734696e6a4c71959d9b3323a32895b2574657c21"


def read_wire():
    text = (HERE / "R29.txt").read_text(encoding="ascii")
    words = text.split()
    if len(words) != 15 or any(len(w) != 10 or set(w) - set(AZ) for w in words):
        raise ValueError("Expected 15 ten-letter groups")
    return [w[i:i+5] for w in words for i in (0, 5)]


def vocabulary(pdf=None):
    if pdf is None:
        data = (HERE / "vocabulary.txt").read_bytes()
    else:
        import pymupdf

        if sha256(pdf.read_bytes()).hexdigest() != PDF_HASH:
            raise ValueError("Expected the CompletePhraseCode1921 PDF")
        with pymupdf.open(pdf) as book:
            scan = "\n".join(book[i].get_text() for i in range(23, 318))
        scan = scan.translate(str.maketrans("80", "SO"))
        tokens = sorted({s.upper() for s in re.findall(r"\b[A-Za-z]{5}\b", scan)})
        data = ("\n".join(tokens) + "\n").encode("ascii")
    if sha256(data).hexdigest() != LIST_HASH:
        raise ValueError("Vocabulary mismatch. Check PDF and PyMuPDF versions.")
    return data.decode("ascii").splitlines()


def shape(word):
    """The positions of first occurrences, e.g. ABABC gives (0,1,0,1,4)."""
    return tuple(word.index(c) for c in word)


class Search:
    def __init__(self, tokens):
        self.buckets = defaultdict(list)
        for token in tokens:
            self.buckets[shape(token)].append(token)

    def index(self, pattern, fixed):
        result = defaultdict(list)
        for token in self.buckets[pattern]:
            result[tuple(token[i] for i in fixed)].append(token)
        return dict(result)

    index = lru_cache(maxsize=128)(index)

    def solve(self, groups):
        """Enumerate injective assignments on all letters present in groups."""
        pending = list(dict.fromkeys(groups))
        plan, known = [], set()

        def cost(word):
            letters = set(word)
            if letters <= known:
                return 0
            # For ordering only. No candidates are pruned by this estimate.
            return len(self.buckets[shape(word)]) / (24 ** len(letters & known))

        while pending:
            word = min(pending, key=cost)
            pending.remove(word)
            first = sorted(set(shape(word)))
            fixed = tuple(i for i in first if word[i] in known)
            new = tuple(i for i in first if word[i] not in known)
            plan.append((word, fixed, new, self.index(shape(word), fixed)))
            known.update(word)

        def visit(depth, table, used):
            if depth == len(plan):
                yield "".join(table.get(c, "-") for c in AZ)
                return
            word, fixed, new, index = plan[depth]
            prefix = tuple(table[word[i]] for i in fixed)
            for match in index.get(prefix, ()):
                if any(match[i] in used for i in new):
                    continue
                extra = {word[i]: match[i] for i in new}
                yield from visit(depth + 1, {**table, **extra}, used.union(extra.values()))

        yield from visit(0, {}, set())

    def omissions(self, groups):
        # Removing a distinct group withholds all of its occurrences.
        words = list(dict.fromkeys(groups))
        for i, word in enumerate(words):
            yield word, list(self.solve(words[:i] + words[i+1:]))


def complete(partial):
    for unused in permutations(sorted(set(AZ) - set(partial))):
        it = iter(unused)
        yield "".join(next(it) if c == "-" else c for c in partial)


def reciprocal(key):
    return all(c != d and key[AZ.index(d)] == c for c, d in zip(AZ, key))


def main():
    wire = read_wire()
    words = vocabulary(Path(sys.argv[1]) if len(sys.argv) == 2 else None)
    search = Search(words)
    print("Vocabulary size", len(words))
    print("Fits including all groups", len(list(search.solve(wire))))
    fits = [(g, k) for g, keys in search.omissions(wire) for k in keys]
    print("Omissions and fits", fits)
    (omit, partial), = fits
    full = list(complete(partial))
    paired = [k for k in full if reciprocal(k)]
    print("Completions", len(full), "paired", paired)
    key, = paired
    trans = str.maketrans(AZ, key)
    body = [g for g in wire if g != omit]
    codes = [g.translate(trans) for g in body]
    print(" ".join(codes))
    predicted = 0
    for g, keys in search.omissions(body):
        answers = {g.translate(str.maketrans(AZ, k)) for p in keys for k in complete(p)}
        if len(keys) != 1 or answers != {g.translate(trans)}:
            raise ValueError("Group not uniquely predicted " + g)
        predicted += 1
    print("Unique predictions after refitting", predicted)


if __name__ == "__main__":
    main()
