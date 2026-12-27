"""Point at stock phrases, unwanted punctuation, and leftover markup in a draft.

python textcheck.py draft.docx
python textcheck.py post.md --allow emdash semicolon
python textcheck.py report.txt --ban "synergy" "sinergi"

Reads .txt, .md, .docx. Standard library only. It lists candidates, and the writer decides.
"""
import argparse
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree

STOCK = [
    r"in today's (fast-paced|digital|modern)", r"in the digital age", r"it is (important|worth) (to note|noting|mentioning)",
    r"it's (important|worth) (to note|noting|mentioning)", r"game[- ]changer", r"\bdelve", r"\bseamless(ly)?\b", r"\btapestry\b",
    r"\bunlock(s|ing)? the (power|potential)", r"not (just|only|merely) [^.?!]{3,60}, (but|it's)", r"\bin conclusion\b", r"let's dive",
    r"di era (digital|modern|globalisasi)", r"seiring (dengan )?perkembangan (zaman|teknologi)", r"penting untuk (dicatat|diketahui|diingat)",
    r"perlu (dicatat|diketahui) bahwa", r"tidak dapat dipungkiri", r"tak dapat dipungkiri", r"secara keseluruhan(,| dapat)",
    r"bukan (sekadar|hanya|cuma) [^.?!]{3,60}(,)? (melainkan|tetapi|tapi)", r"\bmari kita\b", r"dapat disimpulkan bahwa",
    r"memainkan peran(an)? (penting|krusial)", r"solusi (terbaik|inovatif)", r"\brevolusioner\b",
]
MARKS = {
    "emdash": (r"—", "em dash"),
    "endash": (r"(?<!\d)\s?–\s?(?!\d)", "en dash between words"),
    "semicolon": (r";(?!\w*&)", "semicolon"),
    "emoji": (r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", "emoji"),
}
WORKSHOP = r"contexts/|AGENTS\.md|CLAUDE\.md|GEMINI\.md|\bD-\d{3}\b|\bAC-\d+-\d+\b"
MARKUP = r"\*\*|(?<!\w)\*(?=\w)|^#{1,6} |`{1,3}|\[[^\]]+\]\([^)]+\)"
PLACEHOLDER = r"\[(masukkan|insert|taruh|todo|tbd)[^\]]*\]|\bTODO\b|\bTBD\b|lorem ipsum|Error! Reference"
WORD = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def docx_lines(path):
    with zipfile.ZipFile(path) as archive:
        body = ElementTree.fromstring(archive.read("word/document.xml"))
    for paragraph in body.iter(f"{WORD}p"):
        yield "".join(node.text or "" for node in paragraph.iter(f"{WORD}t"))


def plain_lines(path):
    fenced = False
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
            yield ""
            continue
        yield "" if fenced else line


def find(lines, pattern, flags=re.I):
    for number, line in enumerate(lines, 1):
        for match in re.finditer(pattern, line, flags):
            start = max(0, match.start() - 35)
            yield number, line[start:match.end() + 35].strip()


def show(title, hits, limit):
    if not hits:
        return 0
    print(f"\n## {title}: {len(hits)}")
    for number, snippet in hits[:limit]:
        print(f"- {number}: {snippet}")
    if len(hits) > limit:
        print(f"- ... and {len(hits) - limit} more")
    return len(hits)


def main():
    parser = argparse.ArgumentParser(description="Point at generic patterns in a draft.")
    parser.add_argument("file")
    parser.add_argument("--allow", nargs="*", default=[], choices=[*MARKS, "markup", "workshop", "stock"])
    parser.add_argument("--ban", nargs="*", default=[], help="extra words or phrases to flag")
    parser.add_argument("--max", type=int, default=10, help="examples per group")
    args = parser.parse_args()

    path = Path(args.file)
    kind = path.suffix.lower()
    if not path.is_file():
        sys.exit(f"File not found: {path}")
    if kind not in {".txt", ".md", ".docx"}:
        sys.exit("Supported: .txt, .md, .docx")
    lines = list(docx_lines(path) if kind == ".docx" else plain_lines(path))

    where = "paragraph" if kind == ".docx" else "line"
    words = sum(len(line.split()) for line in lines)
    print(f"# {path.name}: {words} words. Numbers are the {where}.")

    total = 0
    if "stock" not in args.allow:
        total += show("Stock phrases", sorted(hit for p in STOCK for hit in find(lines, p)), args.max)
    for key, (pattern, label) in MARKS.items():
        if key not in args.allow:
            total += show(label.capitalize(), list(find(lines, pattern)), args.max)
    if kind != ".md" and "markup" not in args.allow:
        total += show("Leftover markup", list(find(lines, MARKUP)), args.max)
    if "workshop" not in args.allow:
        total += show("Workshop leaking into the text", list(find(lines, WORKSHOP, 0)), args.max)
    total += show("Placeholders and broken references", list(find(lines, PLACEHOLDER)), args.max)
    if args.ban:
        total += show("Banned by the user", list(find(lines, "|".join(map(re.escape, args.ban)))), args.max)

    sentences = [s for line in lines for s in re.split(r"(?<=[.!?])\s+", line) if len(s.split()) > 2]
    long_ones = [s for s in sentences if len(s.split()) > 40]
    if long_ones:
        print(f"\n## Sentences over 40 words: {len(long_ones)}")
        for sentence in long_ones[:5]:
            print(f"- {' '.join(sentence.split()[:14])} ...")
    print(f"\n{total} places to look at." if total or long_ones else "\nNothing flagged.")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
