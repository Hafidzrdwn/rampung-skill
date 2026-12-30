# Revising after feedback

For notes from a supervisor, examiner, journal reviewer, client, or editor. The measure is that each note can be checked off by the person who wrote it.

## 1. Collect every note

Read all of it before changing anything: comments in the document, email, chat, scribbles on paper, a recording of the defense. Copy each note in its own words, one row each, and split a note that asks two things.

| ID | From | Note, as written | Place | Kind | Plan | Status |
|---|---|---|---|---|---|---|
| R1-03 | Reviewer 1 | "..." | 3.2, p. 41 | Must, choice, unclear, disagree | ... | Open, done, waiting |

Keep it in `docs/REVISIONS.md` when there are more than about ten or a second round is likely. Keep the version that was reviewed untouched, and work on a copy.

Comments in a Word file are not in the running text, so read `word/comments.xml` or open the file in Word. If handwriting or a recording is unclear, ask the user what was meant.

## 2. Sort before fixing

1. **Large to small:** question and method, then analysis, then structure, then argument, then language and format. Fixing commas in a section that will be cut is wasted.
2. **Find the shared cause.** Five notes about confusing results may be one missing definition.
3. **Mark what needs the user:** new data, a rerun, a change of claim, an opinion only they can give.
4. **Contradictions:** when two people ask for opposite things, show both notes side by side and suggest a way out. The user asks the supervisor or editor, who decides.
5. **Unclear notes:** write the question the user can send, with your best guess in it: "By 'deepen the theory', do you mean adding the acceptance model to 2.3?"

Show the sorted table with the effort for each large item, and get a yes.

## 3. Make the change

- Change the text, not only the reply. If a reviewer misunderstood, other readers will too, so the passage gets clearer even when the content was right.
- Follow each change through: abstract, tables, conclusion, slides, numbering, and the bibliography.
- New claims need sources and new numbers need a run, as always. Nothing is promised as done that was not done.
- Use tracked changes or highlighting if the reader expects it. Otherwise deliver a clean copy and a marked copy.

## 4. When the note is wrong

Disagreeing is allowed when it is argued. Thank them for the point, say what you keep and why, give the evidence with its source, and offer something: a clearer sentence, an added limit, a check that was run. A supervisor's or examiner's required change is normally made. If the user believes it harms the work, help them raise it in conversation first.

## 5. The response document

One block per note, in the original order, so that nothing seems skipped:

> **R1-03.** "The sample is too small to support this claim."
> **Response.** We agree. We narrowed the claim to the three branches studied and added the limit.
> **Change.** Section 5.2, p. 58: "In these three branches, ..."

- Quote the note in full, answer in the first sentence, then point to section and page in the new version, with the new wording if it is short.
- For a journal: a short opening letter to the editor with the main changes, then the blocks per reviewer. Follow the journal's own instructions and deadline.
- For a thesis: the revision form the faculty uses, filled with note, change, and page, ready for signature.
- Polite and plain. One thank you at the start is enough.

## 6. Before sending back

- Every row is done, or answered with a reason, or waiting with a name and date
- Page and section numbers in the response match the final file
- The abstract and conclusion still say what the results say
- `scripts/citecheck.py` and `scripts/textcheck.py` run on the new version
- The user has read every reply, because it goes out under their name
