"""Check the numerical transcription, reading, reader and evidence bundle offline."""
from base64 import b64decode
from hashlib import sha256
import json
from pathlib import Path
import sys
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "scripts"))
from decipher import align, check, files


def literal(row):
    if row["basis"] == "cancel":
        return "×"
    if row["basis"] == "silent":
        return "∅"
    if row["series"] == "bare" or row["basis"] in {"open", "proposed", "damaged"}:
        return "[" + row["original"] + "]"
    return row["unamended"].upper()


def check_lines(rows):
    """Compare the displayed pairs directly to the unamended transcription."""
    source = (HERE / "original/transcription.txt").read_bytes()
    check(sha256(source).hexdigest() ==
          "47ade5c32bcc4f22d57edde036d253b2c7ca53b2c350148c6d458fce2a43ea5c",
          "The source transcription changed")
    original = [line.split()[1:] for line in source.decode("utf-8").splitlines()
                if line and line[0].isdigit()]
    page = (HERE / "lines.md").read_text(encoding="utf-8")
    pairs = page.split("```text\n", 1)[1].split("\n```", 1)[0].split("\n\n")
    check(len(original) == len(pairs) == 20, "Expected 20 lines")
    for i, block in enumerate(pairs, 1):
        top, bottom = block.splitlines()
        line = [row for row in rows if row["line"] == i]
        check(top.split() == [f"{i:02d}"] + original[i-1], f"Ciphertext on line {i}")
        check(bottom.split() == [literal(r) for r in line], f"Reading on line {i}")


def check_reader(rows, words, key, counts):
    reader = (HERE / "Leopold-1680.html").read_text(encoding="utf-8")
    blob = reader.split('<script id="data" type="application/json">', 1)[1]
    data = json.loads(blob.split("</script>", 1)[0])
    check(data["rows"] == rows and data["words"] == words, "Reader alignment")
    check(data["key"] == [dict(**k, uses=counts[i]) for i, k in key.items()], "Reader key")
    jpeg = reader.split("data:image/jpeg;base64,", 1)[1].split('"', 1)[0]
    check(b64decode(jpeg, validate=True) == (HERE / "sources/leopold.jpg").read_bytes(),
          "Reader image")


def check_bundle():
    """No extraction or execution of files in the archive."""
    prefix = "Leopold-1680/"
    with ZipFile(HERE / "Leopold-1680-evidence.zip") as archive:
        manifest = archive.read(prefix + "SHA256SUMS").decode("utf-8").splitlines()
        seen = set()
        for line in manifest:
            digest, name = line.split("  ", 1)
            path = (HERE / name).resolve()
            check(HERE in path.parents and name not in seen, "Invalid manifest path")
            seen.add(name)
            content = archive.read(prefix + name)
            check(sha256(content).hexdigest() == digest, "Archive mismatch in " + name)
            # The web pages add repository links and instructions for downloading.
            if path.is_file() and name not in ("README.md", "METHOD.md", "SOURCES.md"):
                check(path.read_bytes() == content, "Published copy differs in " + name)
        check(len(archive.namelist()) == len(seen) + 1, "Unexpected archive member")
    return len(seen)


def main():
    for name, result in files().items():
        check((HERE / "results" / name).read_bytes() == result.encode("utf-8"),
              "Reading changed in " + name)
    rows, words, key, counts = align()
    check_lines(rows)
    check_reader(rows, words, key, counts)
    total = check_bundle()
    print(f"Checked {len(rows)} positions across 20 lines, {len(words)} word slots, "
          f"the offline reader and {total} file hashes.")
    print("Nine unbarred word codes and four disputed readings remain provisional.")


if __name__ == "__main__":
    main()
