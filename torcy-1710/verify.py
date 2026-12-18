"""Checks for Torcy to d'Huxelles and Polignac, 3 April 1710. Python 3.9+."""

from base64 import b64decode
from hashlib import sha256
from itertools import groupby
from pathlib import Path
import csv
import json
import subprocess
import sys


HERE = Path(__file__).resolve().parent
DATA = HERE / "evidence"


def text(name):
    return (HERE / name).read_text(encoding="utf-8")


def rows(name):
    with (DATA / (name + ".tsv")).open(encoding="utf-8", newline="") as src:
        return list(csv.DictReader(src, delimiter="\t"))


def body(name):
    return [line for line in text(name).splitlines() if line and not line.startswith("#")]


def digests():
    checked = set()
    for line in text("SHA256SUMS.txt").splitlines():
        digest, name = line.split("  ", 1)
        path = HERE / name
        assert HERE in path.resolve().parents and not path.is_symlink()
        assert name not in checked and sha256(path.read_bytes()).hexdigest() == digest, name
        checked.add(name)
    assert {"verify.py", "evidence/verify.py", "Torcy-1710.html", "Torcy-1710.pdf"} <= checked
    print(f"Verified {len(checked)} file digests.")


def transcription():
    table = {r["figure"]: r["fixed_value"] for r in rows("key")}
    assert len(table) == 285 and table == json.loads(text("evidence/key.json"))
    figures = body("source/torcy_ct.txt")
    lines = rows("lines")
    assert len(figures) == 76 and figures == [r["figures"] for r in lines]
    flat = " ".join(figures).split()
    assert len(flat) == 690 and flat == text("source/torcy_groups.txt").split()
    assert flat == [r["figure"] for r in rows("occurrences")]
    assert body("evidence/validation.tsv") == [g + "\t" + table[g] for g in flat]
    reading = body("evidence/decryption.txt")
    assert len(reading) == len(lines)
    doc = text("lines.md")
    start = 1
    for s, values, line in zip(figures, reading, lines):
        assert int(line["first"]) == start
        start += len(s.split())
        assert int(line["last"]) == start - 1
        assert values == line["fixed_values"] == " ".join(table[x] for x in s.split())
        assert "\n" + s + "\n" + values + "\n" in doc
    assert start == 691
    print("Both transcriptions, 76 lines, 690 substitutions and 285 fixed values agree.")


def unmark(s):
    return s.replace("[", "").replace("]", "")


def reading():
    align = rows("words")
    assert len(align) == 418
    for r, span in zip(align, rows("spans")):
        for field in ("id", "first", "last", "figures", "section"):
            assert r[field] == span[field]
        assert r["fixed_values"] == span["split"]
        assert unmark(r["marked_reading"]) == r["reading"] == unmark(span["reading"])
    passages = [" ".join(row["marked_reading"] for row in group)
                for _, group in groupby(align, key=lambda row: row["section"])]
    assert passages == body("evidence/marked-fr.txt")
    letter = text("Letter.md")
    for short, lang in (("fr", "french"), ("en", "english")):
        paragraphs = text("evidence/" + lang + ".txt").strip().split("\n\n")
        assert len(paragraphs) == 10 and all(p in letter for p in paragraphs)
        marked = body("evidence/marked-" + short + ".txt")
        assert [unmark(s) for s in marked] == [unmark(p) for p in paragraphs[3:9]]
    print("The French and English texts agree with the marked readings and the edition.")


def reader():
    page = text("Torcy-1710.html")
    data, sep, encoded = page.partition("const D=")[2].partition(",scans=")
    assert sep
    data = json.loads(data)
    scans = json.loads(encoded.partition(";\n")[0])
    for field in ("key", "occurrences", "spans", "sections", "sources", "notes", "trial"):
        assert data[field] == rows(field), field
    assert data["st"] == json.loads(text("evidence/checks.json"))
    examples = rows("parallels")
    assert len(examples) == len(data["parallels"]) == 168
    for record, shown in zip(examples, data["parallels"]):
        assert all(shown[k] == v for k, v in record.items())
        assert shown["photo"] in scans
    inventory = rows("scans")
    assert len(inventory) == len(scans) == 46
    assert set(scans) == {r["reader_id"] for r in inventory}
    for r in inventory:
        name = r["reader_id"]
        prefix, content = scans[name].split(",", 1)
        assert prefix == "data:image/jpeg;base64"
        raw = b64decode(content, validate=True)
        assert sha256(raw).hexdigest() == r["sha256"] and len(raw) == int(r["bytes"])
        assert data["dim"][name] == [int(r["width"]), int(r["height"]), r["record_url"]]
    print("The reader matches the tables and contains the 46 listed scans.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run Python without -O so checks are enabled.")
    digests()
    transcription()
    reading()
    reader()
    subprocess.run([sys.executable, "-B", str(DATA / "verify.py")], check=True,
                   stdout=subprocess.PIPE, cwd=HERE)
    print("The support counts, draft comparisons and separate trial agree with checks.json.")
    print("These checks cannot authenticate a transcription or establish a translation.")
