"""Check the two text editions and their source-unit tables using only Python 3."""

import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
EDITIONS = {
    "frachetta": ("2eacdfa9ce98e8b3905432108d0dce40c32f5bce5e378e7f0c3bdd03c102844f", 33, 2095),
    "aldobrandini": ("0b1a5ecff7814e61b4a0f7904af2b3a227009d56820f4d66fe1b9358d9c67307", 85, 4637),
}


def check(condition, context):
    if not condition:
        raise ValueError(context)


def verify_edition(name, digest, lines, count):
    source = (DATA / (name + ".json")).read_bytes()
    check(hashlib.sha256(source).hexdigest() == digest, name + " edition checksum")
    edition = json.loads(source)
    page = (ROOT / (name + ".md")).read_text(encoding="utf-8")
    check(len(edition["rows"]) == lines, name + " line count")
    entries = []
    for line in edition["rows"]:
        identifier = line["id"]
        check(identifier == f"{line['folio']}-{line['number']}", identifier)
        check(f"| {line['original']} | {line['french']} |" in page, identifier)
        for pos, mark in enumerate(line["units"], 1):
            check(pos == mark["position"], f"{identifier} position {pos}")
            if mark["kind"] == "cipher":
                check(mark["reading"] in mark["alternatives"], f"{identifier} sign {pos}")
                check(mark["alternatives"] == mark["family"].split("/"), identifier)
            entries.append([identifier, str(pos), mark["kind"], mark["family"],
                            " / ".join(mark["alternatives"]), mark["reading"],
                            mark.get("familyNote", "")])
    check(len(entries) == count, name + " unit count")
    with (DATA / (name + ".tsv")).open(encoding="utf-8", newline="") as table:
        rows = csv.reader(table, delimiter="\t")
        check(next(rows) == ["line", "position", "kind", "family", "alternatives",
                             "reading", "family_note"], name + " table header")
        check(entries == list(rows), name + " source-unit table")
    for paragraph in edition["english"]:
        check(paragraph["text"] in page, str(paragraph["lines"]))
    for language in ("english", "original", "french"):
        check(edition["closing"][language] in page.replace("  \n", "\n"), name + " signature")
    print(f"{name} | {lines} lines | {count:,} units | French and English checked")
    return edition


def main():
    editions = {key: verify_edition(key, *args) for key, args in EDITIONS.items()}
    lines = {r["id"]: r["units"] for e in editions.values() for r in e["rows"]}
    notes = {n["id"]: n for e in editions.values() for n in e["notes"]}
    text = (ROOT / "notes.md").read_text(encoding="utf-8")
    check(len(notes) == 31, "count of distinct editorial notes")
    for n in notes.values():
        check(all(row in lines for row in n["targets"]), n["id"])
        check(all(p in text for p in n["body"]), n["id"])
    with (DATA / "french-glossary.tsv").open(encoding="utf-8", newline="") as file:
        glossary = list(csv.DictReader(file, delimiter="\t"))
        check(len(glossary) == 379, "glossary length")
        targets = set(lines) | {e["closing"]["folio"] + "-closing" for e in editions.values()}
        for note in glossary:
            check(all(line in targets for line in note["lines"].split()), note["lines"])

    key = editions["frachetta"]["key"]
    check(key == editions["aldobrandini"]["key"], "key shared by the two editions")
    for mark in key:
        unit = lines[mark["line"]][mark["position"] - 1]
        check(unit["alternatives"] == mark["values"], mark["class"])

    name = lines["f189-6"][17:24]
    check("".join(m["reading"] for m in name) == "GRATIAN", "chosen name")
    for guess in ("GRATIAN", "GENTIAN"):
        check(all(c in m["alternatives"] for m, c in zip(name, guess)), guess)
    print("f. 189, line 6 | Both GRATIAN and GENTIAN fit the signs.")
    title = lines["f186-31"][12]
    check(title["reading"] == "PAPE" and title["kind"] == "code", "PAPE")
    print("f. 186, line 31 | The edition reads a single sign as PAPE.")
    check(lines["f189-26"][40]["kind"] == "open", "designation at f. 189, line 26")
    money = lines["f189-27"]
    check(money[47]["reading"].startswith("5ᶜ"), "raised c")
    check("".join(x["reading"] for x in money[48:56]) == "MILESCUS", "mil escus")
    print("f. 189, line 27 | 5 × 100 × 1,000 = 500,000 écus.")


if __name__ == "__main__":
    main()
