"""Verify the edition against its digit files using the standard library."""

import csv
import hashlib
import json
import re
from pathlib import Path

import check

ROOT = Path(__file__).resolve().parent
CREDIT = "prinz and GPT-6.3 Astra"


def text(name):
    return (ROOT / name).read_text(encoding="utf-8")


def rows(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def require(test, label):
    if not test:
        raise ValueError(label)


def verify_files():
    paths = set()
    for line in text("Checksums.txt").splitlines():
        digest, name = line.split("  ", 1)
        path = ROOT / name
        require(path.resolve().is_relative_to(ROOT), name)
        require(hashlib.sha256(path.read_bytes()).hexdigest() == digest, name)
        paths.add(name)
    require({"april.tsv", "four-digits.tsv", "wires.tsv", "sources.tsv", "lines.md",
             "verify.py", "check.py", "Pauncefote-1890.pdf", "Read-the-telegram.html"} <= paths,
            "Missing file in checksum list")
    for name in ("README.md", "lines.md", "NOTES.md", "WORKLOG.md", "Read-the-telegram.html"):
        require(CREDIT in text(name), name)
    return len(paths)


def compare_transcriptions():
    data = json.loads(text("Read-the-telegram.html").split("const work=", 1)[1].split(";\n", 1)[0])
    refs = {r["key"]: [r["reference"], r["url"]] for r in rows("sources.tsv")}
    require(data["src"] == refs and len(refs) == 90, "Source links")
    wires = rows("wires.tsv")
    require([w["id"] for w in wires] == list("ABCDEHI"), "Wire set")
    by_wire = {}
    for row in wires:
        wire = row["id"]
        n = int(row["figures"])
        figures = check.read_wire(wire, "scan")
        require(data["num"][wire] == figures and len(figures) == n, wire)
        require(data["info"][wire][3] == row["english_record_or_summary"], wire)
        require(all(k in refs for k in row["source_keys"].split()), wire)
        by_wire[wire] = [figures[i:i + 4] for i in range(0, n - 3, 4)]

    all_units = rows("four-digits.tsv")
    expected = [(k, i, t) for k, units in by_wire.items() for i, t in enumerate(units, 1)]
    require(len(all_units) == len(expected) == 530, "Complete four-digit groups")
    for row, (wire, i, value) in zip(all_units, expected):
        label = f"{wire}{i}"
        require((row["wire"], int(row["unit"]), row["tetrad"]) == (wire, i, value), label)
        require(int(row["first_digit"]) == 4 * i - 3, label)
        matches = [f"{k}{j}" for k, j, v in expected if k != wire and value.isdigit() and v == value]
        require(row["other_wires"].split() == matches, label)

    lines = text("lines.md").split("```text\n")[1:]
    raw, split, copy = (s.split("\n```")[0] for s in lines)
    require(len(raw.splitlines()) == 4 and
            all(len(line.split()) == 6 for line in raw.splitlines()), "Form line lengths")
    require("".join(raw.split()) == check.read_wire("A", "mask"), "Form transcription")
    require(len(split.splitlines()) == 4, "Split lines")
    for a, b in zip(raw.splitlines(), split.splitlines()):
        require(a.replace(" ", "") == re.sub(r"[ |]", "", b[1:]), "Carry across lines")
    phrase = wires[0]["english_record_or_summary"]
    require(" ".join(copy.replace("-\n", "").split()) == phrase, "Typescript")
    for name in ("README.md", "NOTES.md", "Read-the-telegram.html"):
        require(phrase in text(name), name)

    april = rows("april.tsv")
    require(len(april) == 30 and len(set(by_wire["A"])) == 30, "April groups")
    strong = {}
    for i, row in enumerate(april, 1):
        label = f"A{i}"
        unit = by_wire["A"][i - 1]
        require(int(row["unit"]) == i and int(row["digit_start"]) == 4 * i - 3
                and int(row["digit_end"]) == 4 * i, label)
        require(row["reading"] == ("[3/8]767" if i == 25 else unit), label)
        require(data["notes"][str(i)] == [row["possible_sense"], row["assessment"],
                                          row["reason"]], label)
        for keys, column in [("BCDE", "1889_90_matches"), ("HI", "1886_87_matches_if_3")]:
            hits = [f"{k}{j}" for k, j, v in expected if k in keys and v == unit]
            require(row[column].split() == hits, label)
        if row["assessment"] == "Strong":
            strong[unit] = row["possible_sense"]
    require(strong == {"3067": "Your telegram", "4681": "today", "4150": "Government",
                       "2966": "of"}, "Four proposed values")
    pairs = [r.split("|") for r in text("lines.md").splitlines() if re.match(r"^\| [1-4] \|", r)]
    grouped = [v for p in pairs for v in p[3].strip().strip("`").split()]
    require(len(pairs) == 4 and "".join(grouped) == check.read_wire("A", "mask"), "Aligned groups")
    decoded = " ".join(p[4].strip() for p in pairs)
    require(decoded == " ".join(strong.get(v, f"[{v}]") for v in grouped), "Aligned text")
    require([r["unit"] for r in april if r["assessment"] == "Conditional"] == ["25"], "Variant")
    require(sum(bool(r["1889_90_matches"]) for r in april) == 7, "Repeating groups")
    require(sum(len(r["1889_90_matches"].split()) for r in april) == 12, "Pairs")
    for k, count in [("H", 7), ("I", 1)]:
        require(by_wire[k].count("3767") == count and "8767" not in by_wire[k], k)
    require(data["mask"] == check.load("mask"), "Masked data in reader")


def compare_starts():
    for mode, scores in [("mask", (24, 19)), ("scan", (26, 21))]:
        numbers = check.load(mode)
        require(list(map(len, numbers.values())) == [120, 220, 96, 48, 132], mode)
        require(check.common_offsets(numbers, 4) == [12, 2, 0, 0], mode)
        require(check.common_offsets(numbers, 5) == [0] * 5, mode)
        ranked = check.ranked_starts(numbers, check.MAIN)
        require(len(ranked) == 1024 and ranked[0] == (scores[0], (0,) * 5)
                and ranked[1][0] == scores[1], mode)
        for wire in check.MAIN:
            _, start, first, second, held = check.leave_one_out(numbers, wire)
            require(first > second and start == (0,) * 4 and held[0] > max(held[1:]), wire)
            if wire == "A":
                require(held == [12, 0, 0, 0], "April alone")


def main():
    verified = verify_files()
    compare_transcriptions()
    compare_starts()
    print(f"{verified} files checked. 120 April digits, 30 units, 7 telegrams, 530 complete groups.")
    print("Four strong proposals and one conditional. Both offset tests reproduced.")


if __name__ == "__main__":
    main()
