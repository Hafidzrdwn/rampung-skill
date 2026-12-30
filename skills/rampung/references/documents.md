# Formatted documents

Thesis, proposal, paper, essay, project or internship report, book, module, manual. Prose rules are in `writing.md`, sources in `sources.md`, method and analysis in `research.md`, feedback rounds in `revision.md`.

## Contents

1. Ask first
2. Rhythm
3. Structures
4. Layout
5. Tables, figures, formulas
6. Producing the file
7. Final check

## 1. Ask first

1. Guide, template, or a good example to follow? If yes, it decides the format.
2. New file, continue a draft, or edit in place? Working format (DOCX, Google Docs, LaTeX, Markdown) and final format (PDF, print, web)?
3. Language and citation style
4. Length limits, chapters required, parts written by others
5. Images: search for licensed ones, take screenshots, make diagrams, user supplies them, or placeholders for now
6. Names, IDs, institution, logo, supervisor, year for the cover
7. Rhythm and checkpoints, below

## 2. Rhythm

Suggest one with your reason, considering length, how complete the material is, and the user's AI plan. The user decides.

| Rhythm | Recommend when |
|---|---|
| Outline, each chapter, final | Thesis, book, strict reader, unsettled argument |
| Outline, batches, final | Report with clear structure and most data ready |
| One go | Everything on the readiness list is true |

**Ready for one go:** guide read, outline approved, all data and results final, sources collected and read, images available, names and cover data confirmed. If something is missing, say what it is, because a long text on weak material means a long rewrite.

Whatever the rhythm, agree on the outline first. Write each chapter's one-sentence message before its text.

## 3. Structures

The guide always wins. Use these when there is none.

| Type | Usual parts |
|---|---|
| Research paper | Title, abstract, introduction with gap and contribution, method, results, discussion, conclusion, references |
| Systematic review | Question, protocol, search, screening flow, quality appraisal, synthesis, limits |
| Thesis, Indonesian common form | Pendahuluan, tinjauan pustaka, metodologi, hasil dan pembahasan, penutup |
| Thesis proposal | Background with evidence, problem, aims, related work and gap, method, schedule |
| Course paper (makalah) | Introduction, discussion by subtopic, closing |
| Project or exam report | Task and context, approach, steps with evidence, results, meaning, limits, how to rerun |
| Internship report | Organization, unit and role, activities, one deeper problem and solution, reflection |
| Book or e-book | Promise to the reader, chapter plan where each chapter changes what they can do, examples, summary |
| Module | See `learning.md` |

One thread must run through a study: problem, question, method, result, and conclusion answer each other one to one. The table for it is in `research.md`, section 1.

## 4. Layout

Without a guide, offer these and confirm.

| Aspect | Indonesian academic default | General default |
|---|---|---|
| Paper and margins | A4, left 4 cm, others 3 cm | A4 or Letter, 2.5 cm |
| Font | Times New Roman 12, chapter title 14 bold | One readable family, 11 to 12 |
| Spacing | 1.5 body, 1.0 to 1.15 in tables | 1.15 to 1.5 |
| Alignment | Justified, first line indented about 1 cm | Left aligned |
| Headings | BAB I centered, then 1.1, 1.1.1 | Numbered or plain, three levels at most |
| Page numbers | Roman for front matter, Arabic from chapter one | From page one, none on the cover |

- Use the program's real heading styles, so the table of contents, lists of tables, and lists of figures build themselves.
- Start chapters with "page break before" in the style, not with empty paragraphs.
- Keep headings with the next paragraph, and table captions and header rows with their table.
- Text is black, no lines under headings, no decoration the guide did not ask for.

## 5. Tables, figures, formulas

- Table captions above, figure captions below, numbered by field so they renumber themselves.
- Every table and figure is mentioned and explained in the text, near where it appears.
- Scale images in proportion so image and caption share a page.
- Diagrams follow `diagrams.md`: right type, right notation, editable source kept.
- Screenshots come from the real, running system. Automate them when many are needed, and hide personal data.
- A missing image gets a visible placeholder with what belongs there and its caption, and goes on the list for the user. Write the placeholder in the document's language, for example `[masukkan gambar: halaman login, tampilan ponsel]`.
- Formulas use real equations: Word equations in DOCX, LaTeX in LaTeX or Markdown, KaTeX on the web. Define each symbol once.

## 6. Producing the file

1. Load an installed document skill if there is one. Otherwise build with a script (`python-docx`, LaTeX, or HTML to PDF).
2. For content with many numbers, generate tables from the result files instead of typing them.
3. Leave the original as it is and save a new version, unless told to edit in place. When editing, keep the author's styles.
4. Table of contents and caption fields may need updating in Word: tell the user to press Ctrl+A, then F9, before exporting.

## 7. Final check

Convert to PDF or images and look at every page.

- Each requirement in the guide has a place in the document
- Every number traces to its source, and text, tables, and figures agree
- Citations and bibliography match both ways (`scripts/citecheck.py`), links open
- No blank pages, orphan headings, repeated table headers, broken references, or captions stuck at 1
- No placeholder left, or all of them listed for the user
- Language edited by the two passes in `writing.md`
- File name and format as the submission rules ask
