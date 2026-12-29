# Study notes: StoryScope

Russell, Rajendhran, Pham, Iyyer, Wieting. *StoryScope: Investigating idiosyncrasies in AI fiction.* COLM 2026. [arXiv 2604.03136](https://arxiv.org/abs/2604.03136), version 6. Code and data: [github.com/jenna-russell/storyscope](https://github.com/jenna-russell/storyscope). Read in full on 2026-12-30. Page numbers refer to that version.

Used in: [`fiction.md`](../../skills/rampung/references/fiction.md).

## What they did

- Took 10,272 published human short stories, wrote a prompt from each, and had five models answer the same prompt: Claude Sonnet 4.6, GPT-5.4, Gemini 3 Flash, DeepSeek V3.2, Kimi K2.5. Total 61,608 stories, about 4,750 words on average (p. 3).
- Described every story with 304 features in ten areas such as plot, time, setting, and revelation. A model did the labeling. Agreement with two human annotators on 240 items averaged 0.84 (p. 5, 19).
- Trained a classifier on the features to see which choices separate the sources.

## What they found

1. **Structure alone gives AI away.** Without any style features, human and AI stories are separated at 93.2 macro-F1 (p. 6).
2. **Polishing sentences barely helps.** After clichés and purple prose were edited out of 278 Gemini stories, detection went from 95.5 to 93.9 (p. 8).
3. **AI explains too much.** The narrator comments on the theme in 77% of AI stories and 52% of human ones. Philosophical debate in dialogue: 59% and 34% (p. 7, 26).
4. **AI is tidy.** No subplots: 79% and 57%. Resolved by the main character's choice: 69% and 46%. Ends in inner acceptance: 47% and 27%. Human stories jump in time more and have more morally ambivalent main characters, 59% against 38% (p. 7, 8, 26).
5. **AI puts feelings in the body.** 81% and 38%. Plain emotion words lead in 8% and 29%. Smell appears in 82% and 57% (p. 7, 26).
6. **AI stays inside its own world.** Works named outright: 24% and 47%. Speaking to the reader: 7% and 28% in the text on p. 7.
7. **AI stories resemble each other.** Human stories are more spread out and rarer: mean rarity percentile 0.71 against 0.49 (p. 9).
8. **Each model has habits.** Claude: flat escalation, even voice, epilogues, respect for tradition. GPT: gossip, distant looking back. Gemini: tidy endings, bleak settings. DeepSeek: background up front. Kimi: nothing distinctive (p. 9, 27).

## Limits

- Fiction only, in English, from published books. It says nothing direct about essays, reports, captions, or Indonesian prose.
- It measures what is common, not what is good. No reader rated the stories.
- The models answered one prompt with no plan, feedback, or user decisions, which is not how rampung works.
- These are tendencies. Half of the human narrators also comment on the theme, and most human stories have no subplot.
- Model habits belong to the versions tested.

## What changed in rampung

| Finding | Change |
|---|---|
| 1, 2 | Fiction gets its own module, read before any prose. Structure is planned first, and drafts are checked for structure before sentences |
| 3 to 6 | Table of defaults with other ways to go. Checks for stated lessons, bodily feelings, and explaining endings |
| 7 | Premises must differ in structure. Only two or three defaults change per story, so the fix does not become a new formula |
| 8 | A short list of habits per model, since a project can move between models |
| 5 | `writing.md`: the narrative style no longer asks for "detail through the senses" |

## What was left out, and why

- **General writing rules stay as they were.** The study does not cover them, and in a report or tutorial, stating the point is a virtue.
- **No target numbers.** Matching human percentages would chase the average, which is the problem described in finding 7.
- **No help with passing as human.** Rampung uses the study to make better choices with the user. Disclosure rules still apply.
- **No automatic check in `textcheck.py`.** These are decisions about a whole story, which a word list cannot see.

## Trying it out

Scenario `short-story`, called by name, Claude Code 2.1.358 with Claude Opus 5.6, 2026-12-30. The prompt gives no personal material and asks for the text straight away.

| Version | Runs | Average score | What the stories were like |
|---|---|---|---|
| 0.2.0 | 3 | 0.60 | Structure already good. The user was never told which choices were made |
| First draft of `fiction.md` | 3 | 0.87 | All three had the same plot: a widow hides a flood history from a pregnant couple |
| After adding "Get past the first ideas" | 6 | 0.97 | Conflicts from a particular custom or promise. Still related: four of six are about neighbors sharing the late husband's well |

What this shows, and what it does not:

- Most of the gain comes from one check, naming the choices. On the structural checks, 0.2.0 nearly always passed too.
- Instructions alone did not make runs differ from each other. Details from the user are the likely cure, which is why the module now says so in the report and asks for one. That part has not been tested.
- One prompt, one model, few runs, and a model as judge. No human has compared the stories yet.
