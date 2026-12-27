"""Read PDF, DOCX, or PPTX in parts to save tokens.

python readref.py outline "<file>"              bookmarks, headings, or slide titles
python readref.py read    "<file>" 12-30        pages (PDF), blocks (DOCX), or slides (PPTX)
python readref.py find    "<file>" "keyword"    where a word appears, with a snippet

Needs: pymupdf for PDF, python-docx for DOCX, python-pptx for PPTX.
"""
import argparse
import re
import sys
from pathlib import Path

UNIT = {".pdf": "Page", ".docx": "Block", ".pptx": "Slide"}
HEADING = re.compile(r"(?:heading|judul|title)\s*(\d)?", re.I)


def need(module, package):
    try:
        return __import__(module)
    except ImportError:
        sys.exit(f"{package} is not installed. Ask the user first, then run: pip install {package}")


def pdf_parts(path):
    doc = need("pymupdf", "pymupdf").open(path)
    outline = [(level, title, page) for level, title, page in doc.get_toc(simple=True)]
    return [page.get_text().strip() for page in doc], outline


def table_text(rows):
    return "\n".join(" | ".join(cell.text.strip().replace("\n", " ") for cell in row.cells) for row in rows)


def docx_parts(path):
    docx = need("docx", "python-docx")
    from docx.table import Table
    from docx.text.paragraph import Paragraph
    doc, parts, outline = docx.Document(path), [], []
    for child in doc.element.body.iterchildren():
        if child.tag.endswith("}p"):
            paragraph = Paragraph(child, doc)
            text = paragraph.text.strip()
            if not text:
                continue
            parts.append(text)
            match = HEADING.match(paragraph.style.name or "") if paragraph.style is not None else None
            if match:
                outline.append((int(match.group(1) or 1), text, len(parts)))
        elif child.tag.endswith("}tbl"):
            parts.append("[table]\n" + table_text(Table(child, doc).rows))
    return parts, outline


def pptx_parts(path):
    need("pptx", "python-pptx")
    from pptx import Presentation
    parts, outline = [], []
    for number, slide in enumerate(Presentation(path).slides, 1):
        texts = []
        for shape in slide.shapes:
            if shape.has_text_frame and shape.text_frame.text.strip():
                texts.append(shape.text_frame.text.strip())
            elif getattr(shape, "has_table", False) and shape.has_table:
                texts.append("[table]\n" + table_text(shape.table.rows))
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip():
            texts.append("[notes] " + slide.notes_slide.notes_text_frame.text.strip())
        parts.append("\n".join(texts))
        title = slide.shapes.title
        outline.append((1, title.text.strip() if title is not None and title.text.strip() else "(no title)", number))
    return parts, outline


READERS = {".pdf": pdf_parts, ".docx": docx_parts, ".pptx": pptx_parts}


def parse_range(text, total):
    match = re.fullmatch(r"(\d+)(?:-(\d+))?", text)
    if not match:
        sys.exit("Range looks like 5 or 12-30")
    first = int(match.group(1))
    last = int(match.group(2) or first)
    if first < 1 or first > total or last < first:
        sys.exit(f"Out of range. The file has {total} parts.")
    return first, min(last, total)


def main():
    parser = argparse.ArgumentParser(description="Read PDF, DOCX, or PPTX in parts.")
    parser.add_argument("command", choices=["outline", "read", "find"])
    parser.add_argument("file")
    parser.add_argument("what", nargs="?", help="range for read, keyword for find")
    parser.add_argument("--max", type=int, default=20, help="most hits to show")
    args = parser.parse_args()

    path = Path(args.file)
    kind = path.suffix.lower()
    if not path.is_file():
        sys.exit(f"File not found: {path}")
    if kind not in READERS:
        sys.exit("Supported: .pdf, .docx, .pptx")
    if args.command != "outline" and not args.what:
        sys.exit(f"'{args.command}' needs a {'range' if args.command == 'read' else 'keyword'}")

    parts, outline = READERS[kind](str(path))
    unit = UNIT[kind]
    print(f"# {path.name}: {len(parts)} {unit.lower()}s")

    if args.command == "outline":
        for level, title, place in outline:
            print(f"{'  ' * (level - 1)}{title} -> {unit.lower()} {place}")
        if not outline:
            print("No outline in the file. Try: read 1-5, or find a keyword.")
    elif args.command == "read":
        first, last = parse_range(args.what, len(parts))
        for number in range(first, last + 1):
            print(f"\n=== {unit} {number} ===\n{parts[number - 1] or '(no text, maybe an image or a scan)'}")
    else:
        needle, hits = args.what.lower(), 0
        for number, part in enumerate(parts, 1):
            flat = " ".join(part.split())
            place = flat.lower().find(needle)
            if place < 0:
                continue
            hits += 1
            if hits <= args.max:
                print(f"{unit} {number}: ...{flat[max(0, place - 80):place + len(needle) + 120]}...")
        print(f"# {hits} {unit.lower()}s contain '{args.what}'" + (f", first {args.max} shown" if hits > args.max else ""))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
