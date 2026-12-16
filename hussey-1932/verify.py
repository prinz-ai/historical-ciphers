"""Reproduce the codewords in R29 and check the recovery with standard Python."""
import csv
from collections import Counter
from hashlib import sha256
from pathlib import Path
from string import ascii_uppercase as AZ

from recover import Search, complete, read_wire, reciprocal, vocabulary


HERE = Path(__file__).resolve().parent
PAIRS = "AT BM CG DI EO FR HY JW KZ LU NP QV SX".split()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_entries():
    with (HERE / "entries.tsv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    require(len(rows) == 27, "Expected 27 distinct book entries")
    blank = {r["code"] for r in rows if not r["entry"]}
    require(blank == {"ZYZWO", "ZYUZY"}, "Unexpected blanks")
    for row in rows:
        printed = int(row["printed_page"])
        offset = 21 if row["entry"] else 17
        require(printed + offset == int(row["pdf_page"]), "PDF page reference")
        if not row["entry"]:
            require(printed == 301, "Private entry on wrong page")
    return {r["code"]: r["entry"] for r in rows}


def alignment(wire, codes, entries):
    out = []
    for i in range(4):
        a = slice(8 * i, 8 * i + 8)
        out.append("Line " + str(i + 1))
        out.append("  Wire    " + " ".join(wire[a]))
        out.append("  Swaps   " + " ".join(codes[a]))
        labels = []
        for word in codes[a]:
            if word not in entries:
                labels.append("[" + word + " absent]")
            else:
                labels.append(entries[word] or "[" + word + " blank]")
        out.append("  Book    " + " | ".join(labels))
        out.append("")
    return "\n".join(out)


def main():
    require(sha256((HERE / "R29.txt").read_bytes()).hexdigest() ==
            "30b810217b5d19807021f7e7a45d236fa0a1f9251b9d2a4f5b907424d8386c37",
            "Transcript differs from the checked copy")
    wire = read_wire()
    tokens = vocabulary()
    search = Search(tokens)
    require(not list(search.solve(wire)), "Unexpected fit including the opening")
    fits = [(g, k) for g, keys in search.omissions(wire) for k in keys]
    require(len(fits) == 1 and fits[0][0] == "FRANK", "Single omission search")
    partial = fits[0][1]
    extensions = list(complete(partial))
    require(len(extensions) == 6, "Unseen letters")
    swaps = {a: b for pair in PAIRS for a, b in (pair, pair[::-1])}
    key = "".join(swaps[c] for c in AZ)
    require([k for k in extensions if reciprocal(k)] == [key], "Paired alphabet")
    trans = str.maketrans(AZ, key)
    codes = [word.translate(trans) for word in wire]
    entries = read_entries()
    require(set(codes[1:]) == set(entries) <= set(tokens), "Unmatched book entry")
    require(codes[0] == "RFTPZ" and codes[0] not in tokens, "Opening test")
    blanks = Counter(w for w in codes[1:] if not entries[w])
    require(blanks == {"ZYZWO": 2, "ZYUZY": 1}, "Private entry count")
    require([word.translate(trans) for word in codes[1:]] == wire[1:], "Reverse")
    text = alignment(wire, codes, entries)
    require((HERE / "alignment.txt").read_text(encoding="utf-8") == text,
            "Line-by-line output differs")
    print(text)
    print("R29 verified. One mapping on 23 observed letters, six completions, one paired.")
    print("145 body letters restored. 26 public phrase groups and 3 private entries.")
    print("FRANK carried separately. Proposed private meanings remain unverified.")


if __name__ == "__main__":
    main()
