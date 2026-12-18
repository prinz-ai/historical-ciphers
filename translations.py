"""Check the English panels in README.md, or refresh them with --write.

GitHub supplies the two theme-aware colours. Ordinary writing stays in the
body colour. A passage sent in cipher links to the corresponding evidence.
"""

import argparse
from html import escape
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def linked(text, source):
    start, end = " " if text.startswith(" ") else "", " " if text.endswith(" ") else ""
    return f'{start}<a href="{source}" title="In cipher · View the source">{escape(text.strip())}</a>{end}'


def panel(title, subtitle, source, paragraphs):
    legend = f'Plaintext &nbsp;·&nbsp; <a href="{source}">In cipher</a>'
    return "\n".join([
        "<details>",
        f"<summary><strong>{escape(title)}</strong> · {escape(subtitle)}</summary>",
        f"<p><sub>{legend}</sub></p>",
        *(f"<p>{p}</p>" for p in paragraphs if p),
        "</details>",
    ])


def torcy():
    """Link each of the six ciphered passages to its bilingual reading."""
    source = "torcy-1710/Letter.md"
    blocks = read("torcy-1710/evidence/english.txt").strip().split("\n\n")
    assert len(blocks) == 10
    ranges = [(1, 162), (163, 275), (276, 435), (436, 604), (605, 651), (652, 690)]
    paragraphs = [escape(s) for s in blocks[:3]]
    for block, (start, end) in zip(blocks[3:9], ranges):
        paragraphs.append(linked(block, f"{source}#groups-{start}-to-{end}"))
    paragraphs.append(escape(blocks[-1]))
    return panel("English translation", "3 April 1710 · Versailles", "torcy-1710/lines.md", paragraphs)


def hellen():
    """Read the English paragraph paired with each French quotation block."""
    output = []
    for month, subtitle, expected in [
        ("September", "7 September 1756 · Dispatch 72", 19),
        ("October", "12 October 1756 · Postscript to dispatch 82 and enclosure", 21),
    ]:
        source = f"hellen-1756/{month}.md"
        blocks = read(source).split("\n\n")
        paragraphs = []
        position = ""
        count = 0
        for i, block in enumerate(blocks):
            if block.startswith("## "):
                position = ""
                if block == "## Enclosure from Colonel Lentulus":
                    paragraphs.append("<em>Enclosure from Colonel Lentulus · 10 October 1756</em>")
            elif block.startswith("### "):
                position = block.split()[1]
            elif block.startswith("> "):
                text = blocks[i + 1].strip()
                assert text and not text.startswith(("#", ">"))
                count += 1
                if not position:
                    paragraphs.append(escape(text))
                    continue
                target = "hellen-1756/lines.md#" + position.lower()
                if position == "S1":
                    assert paragraphs[-1].endswith(" …") and text.startswith("… ")
                    paragraphs[-1] = paragraphs[-1][:-2] + " " + linked(text[2:], target)
                elif position in {"S47", "S299", "S328", "S342", "S373", "S430"}:
                    paragraphs[-1] += " " + linked(text, target)
                else:
                    paragraphs.append(linked(text, target))
        assert count == expected
        if month == "September":
            paragraphs.append("<em>The register breaks off here.</em>")
        output.append(panel("English translation", subtitle, source, paragraphs))
    return "\n\n".join(output)


def clement():
    source = "clement-1522/Reading.md"
    sections = read(source).split("\n## ")[2:-1]
    assert len(sections) == 21
    paragraphs = []
    for section in sections:
        heading, location, original, english, evidence = section.strip().split("\n\n")
        assert original.startswith("> ") and evidence.startswith("**Evidence**")
        text = escape(english)
        if not heading.startswith("Ordinary script"):
            line = location[1:].split(".")[0]
            text = linked(english, f"clement-1522/lines.md#{line}")
        if heading.split(" · ")[0] in ("C", "H", "J", "K", "M", "P", "Q"):
            paragraphs[-1] += " " + text
        else:
            paragraphs.append(text)
    return panel("English translation", "14 May 1522", source, paragraphs)


# Clear addresses, dispatch identifiers and signatures from the linked
# copies. Keep them distinct from dates and names inside the figures.
ENVELOPES = {
    "1281": ("Chicherin, Moscow. Radiogram No. 1281, 15 February 1921.", "Brodowski."),
    "1321": ("Chicherin, Moscow. Radiogram No. 1321, 18 February 1921.", "Brodowski."),
    "43": ("Chicherin, Moscow. Radiogram No. 43, 8 March 1921.", "Kopp."),
    "r885b": ("[Lutovinov?], Berlin.", "No. [1087/S?]."),
    "m156": ("Berlin. [Lutovinov?] No. [136?].", "No. 1704/S."),
    "215": ("Plenipotentiary Lutovinov, Berlin. No. 215.", "No. 2473/S."),
    "m951": ("Plenipotentiary Lutovinov, Berlin.", "23 May 1921. No. [1568/S?]."),
    "257": ("Plenipotentiary Lutovinov, Berlin. Repeat of No. 257.", "No. 3593/S."),
    "579": ("Chicherin, Moscow. Radiogram No. 579, 29 June 1921. Solnze.", "Brodowski."),
    "589": ("Chicherin, Moscow. Radiogram No. 589, 30 June 1921.", "Brodowski."),
    "314": ("Plenipotentiary Brodowski, Berlin. No. 314. Solnze.", "No. 5994/S."),
    "613": ("Chicherin, Moscow. Radiogram No. 613, 7 July 1921. Solnze.", "Kopp."),
    "6015": ("Plenipotentiary Brodowski, Berlin. Solnze.", "8 July. No. 6015."),
    "322": ("Plenipotentiary Brodowski, Berlin. No. 322.", "No. 4190/S."),
    "325": ("Plenipotentiary Brodowski, Berlin. No. 325.", "No. 4191/S."),
    "620": ("Chicherin, Moscow. Radiogram No. 620, 9 July 1921. Solnze.", "Kopp."),
    "8399-s": ("Plenipotentiary, Berlin.", "7 October 1921. No. 8399/S."),
    "1225": ("Chicherin, Moscow.", "2 November. No. 1225. Krestinsky."),
    "9305-s": ("Plenipotentiary, Berlin.", "No. 9305/S."),
}


def telegrams():
    folder = "moscow-berlin-1921"
    entries = re.findall(r"^\| (.*?) \| \[(.*?)\]\(([^)]+)\.md\) \| (.*?) \|",
                         read(f"{folder}/README.md"), re.M)
    assert [entry[2] for entry in entries] == list(ENVELOPES)
    panels = []
    for date, reference, key, subject in entries:
        source = f"{folder}/{key}.md"
        page = read(source)
        if key in ("1225", "9305-s"):
            # The reply quotes the question first.
            english = page.split("\n>\n> ")[-1].split("\n")[0]
        elif key in ("43", "8399-s"):
            end = "The final assertion" if key == "43" else "Spaces, punctuation"
            english = page.split("## English reading\n\n")[1].split("\n\n" + end)[0]
        else:
            english = page.split("**English**\n\n")[1].split("\n\n**")[0]
        assert english and "\n#" not in english and "**" not in english, source
        address, closing = ENVELOPES[key]
        body = [linked(p, source) for p in english.split("\n\n")]
        if key == "322":
            greeting = page.split("**С приветом, Берзин.** “")[1].split("”")[0]
            body.append("<em>Hidden greeting</em> · " + linked(greeting, source))
        panels.append(panel(f"{date} · {reference}", subject, source, [address, *body, closing]))
    return "**English translations**\n\n" + "\n\n".join(panels)


def leopold():
    source = "leopold-1680/README.md"
    english = read(source).split("## English\n\n")[1].split("\n\n")[0]
    paragraphs = ["[Abbreviated salutation]"]
    for line in english.split("\n>\n"):
        # Italics in this edition identify the ordinary script.
        paragraphs.append("".join(escape(t) if i % 2 else linked(t, source + "#spanish")
                                  for i, t in enumerate(line[2:].split("*")) if t))
    return panel("English translation", "14 April 1680", source + "#english", paragraphs)


def hussey():
    text = read("hussey-1932/README.md").split("## The telegram\n\n> ")[1].split("\n")[0]
    assert text.startswith("[FRANK] ")
    # The first five letters do not fit the substitution. Leave them unclassified.
    source = "hussey-1932/groups.md"
    body = ["PHONETTE PEIPING", "<code>[FRANK]</code> " + linked(text[8:], source),
            "<sub>The opening group FRANK remains unexplained.</sub>"]
    return panel("English reading", "24 July 1932", source, body)


def zeschau():
    path = "zeschau-seebach/letters.md"
    letters = read(path).split("\n## ")[1:5]
    panels = []
    for letter in letters:
        date, title = letter.split("\n\n")[:2]
        source = path + "#" + date.lower().replace(" ", "-")
        target = None
        paragraphs = []
        for line in letter.split("\n### Notes on ")[0].splitlines():
            if line.startswith("#### Cipher "):
                target = path + "#cipher-" + line.split()[-1].lower()
            elif line.startswith("**Plain text**"):
                target = None
            elif line.startswith("> "):
                text = line[2:]
                fragment = linked(text, target) if target else escape(text)
                if text.startswith(("of the current year", "[when]", "if only", "entrust them",
                                    "and, in the detailed", "and expressing", "I have the honour to remain, with the highest")):
                    paragraphs[-1] += " " + fragment
                else:
                    paragraphs.append(fragment)
            elif "digits without a verbal reading]" in line:
                count = re.search(r"(\d+) digits without", line)[1]
                paragraphs[-1] += " " + linked(f"[{count} digits without a reading]", target)
        panels.append(panel(date, title.split("**")[1], source, paragraphs))
    return "**English translations**\n\n" + "\n\n".join(panels)


def machain():
    source = "machain/letter.md"
    paragraphs = []
    for i, page in enumerate(read(source).split("\n## Page ")[1:], 1):
        for j, text in enumerate(re.findall(r"^> (.+)$", page, re.M)):
            parts = text.split("**")
            assert len(parts) % 2 == 1
            html = "".join(linked(t, f"{source}#page-{i}") if n % 2 else escape(t)
                           for n, t in enumerate(parts))
            if i > 1 and j == 0:
                paragraphs[-1] += " " + html
            else:
                paragraphs.append(html)
    return panel("English translation", "8 August 1878", source, paragraphs)


# English equivalents of ordinary handwriting in desportes/data/*.tsv.
# Paragraph indexes start at zero. The 5 with raised c is an ordinary
# numeral. The following words "thousand écus" are in cipher.
PLAIN = {
    "frachetta": {
        3: ["The man who is far away speaks of it like a blind man speaking of colours."],
        7: ["five hundred"],
        8: ["I kiss your hands and pray that God grant you prosperity and a long life."],
    },
    "aldobrandini": {
        1: [("Although", "as I have always stated it,"), "down to the present state of things,",
            "that does not suit us, or of little experience of our dispositions, and of passion."],
        2: [("might write to me", "to maintain it to his face."), "difficult to contradict a general report."],
        10: [("there would be enough", "I shall say that")],
        12: [("particular.", "that if")],
    },
}


def desportes():
    panels = []
    for slug, spans in PLAIN.items():
        data = json.loads(read(f"desportes/data/{slug}.json"))
        source = f"desportes/{slug}.md"
        paragraphs = []
        for i, entry in enumerate(data["english"]):
            text = entry["text"]
            if slug == "aldobrandini" and i == 0:
                paragraphs.append(escape(text))
                continue
            target = source + ("#folio-186v" if entry["lines"][0].startswith("f186v") else
                               "#folio-186" if slug == "aldobrandini" else "#french-by-manuscript-line")
            html = ""
            for span in spans.get(i, []):
                start, end = span if isinstance(span, tuple) else (span, span)
                a = text.index(start)
                b = text.index(end, a) + len(end)
                if a:
                    html += linked(text[:a], target)
                html += escape(text[a:b])
                text = text[b:]
            paragraphs.append(html + (linked(text, target) if text else ""))
        paragraphs.append(escape(data["closing"]["english"]).replace("\n", "<br>"))
        panels.append(panel("To " + data["recipient"], "22 July 1593", source, paragraphs))
    return "**English translations**\n\n" + "\n\n".join(panels)


def radio(number, header, closing=""):
    source = f"1918-radio/richi-{number}.md#reading"
    text = read(source.split("#")[0]).split("## Reading\n\n> ")[1].split("\n")[0]
    return panel("English translation", f"RICHI-{number}", source, [header, linked(text, source), closing])


def check_links(html):
    for href in set(re.findall(r'href="([^"]+)"', html)):
        path, _, anchor = href.partition("#")
        page = read(path)
        if anchor:
            headings = re.findall(r"^#+ (.+)$", page, re.M)
            assert any(h.lower().replace(" ", "-") == anchor for h in headings), href


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="refresh the README panels")
    args = parser.parse_args()
    panels = {
        "torcy": torcy(), "hellen": hellen(), "clement": clement(), "moscow": telegrams(), "leopold": leopold(),
        "hussey": hussey(), "zes": zeschau(), "machain": machain(), "desportes": desportes(),
        "richi240": radio(240, "LP from ZÖN. 10 November 1918, 11.05 p.m. Part 1 of 3. RICHI-240."),
        "richi170": radio(170, "LP from NKJ. SSD. LP from ASO for the Admiral and Supreme Army Command. 20.30. RICHI-170.",
                          "BMK 10534. NKJ 724. MR. Telegram dated 24 November."),
    }
    original = updated = read("README.md")
    for key, html in panels.items():
        check_links(html)
        marker = f"<!-- translations:{key} -->"
        end = "<!-- /translations -->"
        assert updated.count(marker) == 1
        before, rest = updated.split(marker)
        after = rest.split(end, 1)[1]
        updated = before + marker + "\n" + html + "\n" + end + after
    assert updated.count("<details>") == updated.count("</details>") == updated.count("<summary>") == 34
    if args.write:
        (ROOT / "README.md").write_bytes(updated.encode("utf-8"))
    elif updated != original:
        raise SystemExit("English panels out of date. Run python3 translations.py --write")
    print("Checked 34 English readings in ten collections.")


if __name__ == "__main__":
    main()
