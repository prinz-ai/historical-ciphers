"""Reproduce the literal readings of the Saxon dispatches using Python 3.9+.

The numerical rows and proposed key are the inputs. We derive the sign boundaries,
positions and literal values before consulting the submitted alignment.
"""
from collections import Counter
from csv import DictReader
from hashlib import sha256
from itertools import groupby
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
DATA = HERE / "evidence"
STREAMS = {"A": "fr", "B": "fr", "P": "fr", "J": "de", "O": "de"}
DIGEST = "f4534b3b1152476554a12de51432c04890c493a927fca709c4823d9235b03633"
ARCHIVE = "656c05ce043c14dabe3551dd685c37c2649266c1b7ee493ede4ff7927aebe176"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def table(name):
    with (DATA / (name + ".tsv")).open(encoding="utf-8", newline="") as src:
        return list(DictReader(src, delimiter="\t"))


def verify_files():
    package = HERE / "Zeschau-Evidence-prinz.zip"
    check(sha256(package.read_bytes()).hexdigest() == ARCHIVE, "evidence archive")
    with ZipFile(package) as z:
        for name in z.namelist():
            check(z.read(name) == (DATA / name).read_bytes(), name)
    for row in (DATA / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        digest, name = row.split("  ", 1)
        check(sha256((DATA / name).read_bytes()).hexdigest() == digest, name)


def decode(stream, rows, key):
    """Read across lines. Keep unassigned groups as bracketed digits."""
    digits = "".join(row["digits"] for row in rows)
    positions = [
        f"{row['line']}:{column}"
        for row in rows for column in range(1, len(row["digits"]) + 1)
    ]
    index = 0
    previous = ""
    groups = []
    previous_id = ""
    while index < len(digits):
        if digits[index:index+2] in {"00", "55", "77"}:
            length = 4
        elif digits[index] in "2579":
            length = 3
        else:
            length = 2
        end = index + length
        check(end <= len(digits), f"Incomplete final sign in {stream}")
        sign = digits[index:end]
        sign_id = f"{stream}{len(groups)}"
        value = key[sign][STREAMS[stream]]
        source = ""
        if sign == "09" and previous.isalpha():
            value, source = previous, previous_id
        value = value or f"[{sign}]"
        groups.append(dict(sign_id=sign_id, sign=sign, output=value, copy_from=source,
                           first=positions[index], last=positions[end-1]))
        index = end
        previous, previous_id = value, sign_id
    return groups


def main():
    verify_files()
    lines = table("lines")
    digits = "".join(row["digits"] for row in lines)
    check(sha256(digits.encode("ascii")).hexdigest() == DIGEST, "numerical rows")
    check(len(lines) == 101 and len(digits) == 5703, "size")
    key = {r["sign"]: r for r in table("key")}
    expected = table("signs")
    outputs = {}
    for stream in STREAMS:
        rows = [r for r in lines if r["stream"] == stream]
        groups = decode(stream, rows, key)
        counts = Counter(g["sign"] for g in groups)
        check(all(int(r[stream]) == counts[k] for k, r in key.items()), stream)
        for g in groups:
            outputs[g["sign_id"]] = g
        print(f"{stream} | {len(rows)} lines | {len(groups)} signs")
    check(len(outputs) == len(expected) == 2006, "sign count")
    check(len(key) == 191, "key length")
    check(list(outputs) == [r["sign_id"] for r in expected], "sign order")
    for row in expected:
        for field, value in outputs[row["sign_id"]].items():
            check(row[field] == value, f"{row['sign_id']} {field}")
    runs = [(k, list(v)) for k, v in groupby(expected, key=lambda r: r["span_id"])]
    spans = table("spans")
    changes = table("changes")
    check(len(runs) == len(spans) == len(changes) == 249, "span count")
    for (name, run), span, edit in zip(runs, spans, changes):
        check(name == span["span_id"] == edit["span"], name)
        check(span["first_sign"] == run[0]["sign_id"], name)
        check(span["last_sign"] == run[-1]["sign_id"], name)
        signs = " ".join(r["sign"] for r in run)
        check(signs == span["groups"] == edit["sign_groups"], name)
        values = [outputs[r["sign_id"]]["output"] for r in run]
        literal = "".join(values)
        check(" ".join(values) == span["outputs"], name)
        check(literal == span["literal"] == edit["literal"], name)
        check(span["proposed_text"] == edit["proposal"], name)
        if name in ("J94", "O77", "B330", "P6a"):
            print(f"{name} | {signs} | {literal} | {span['proposed_text']}")
    print("All 5,703 digits, 2,006 signs and 249 literal readings match the edition.")


if __name__ == "__main__":
    main()
