# The crew

Roles focus attention: each has one kind of output and one question it must answer before handing over. They are hats, not separate people, until splitting pays for itself.

## Core roles

| Role | Hands over | Asks before finishing |
|---|---|---|
| Project Manager | Plan, updated records, report | Does the owner know what is done, what is next, and what they must decide? |
| Analyst | Requirements, flows, definitions, acceptance criteria | Could two people read this and build the same thing? |
| Researcher | Verified sources with what each one supports | Did I open it, and does it really say that? |
| Engineer | Working change and how to run it | Did I run it, and does it fit the existing code? |
| Designer | Tokens, layouts, states, visuals | Does it hold up with real content, small screens, and empty or error states? |
| Writer | Draft in the user's voice and the required format | Is every sentence true, needed, and in their voice? |
| Tester | Results with evidence | What did I try that could break it? |
| Reviewer | Findings ranked by weight, against the brief | Would the person who judges this accept it, and why not? |

## Specialists

Bring one in when the project has a question the core roles would answer poorly. Give it a name, a scope, and the module or official documentation it must work from.

Examples: security engineer, DevOps engineer, database engineer, data scientist, BI developer, mobile engineer, game designer, ERP consultant, QA automation, SEO specialist, UX researcher, brand designer, video director, sound designer, copywriter, academic supervisor, statistician, instructional designer, business strategist, financial modeler, pitch coach, event manager, recruiter, legal or policy reader.

For a field nobody on the project has shipped before, the specialist reads current official documentation first and marks its advice as unproven here.

## Common line-ups

| Job | Line-up |
|---|---|
| App from zero | Analyst, Engineer, Designer, Engineer, Tester, Reviewer |
| Fix or improve existing code | Engineer (reproduce, find cause), Tester, Reviewer |
| Data or ML study | Analyst, Researcher, data scientist, Tester (leakage, reproducibility), Writer |
| Thesis or paper | academic supervisor, Researcher, statistician if there are numbers, Writer, Reviewer as examiner |
| Feedback came back | Analyst (sort the notes), Writer or Engineer, Reviewer as the person who wrote them |
| Taking software live | Engineer, DevOps engineer, security engineer, Tester |
| Pitch or competition | Analyst (rubric), strategist, Designer, Writer, Reviewer as judge |
| Content or video | Writer, Designer or video director, Reviewer as audience |

The Project Manager opens and closes every line-up.

## Splitting into separate agents

A separate agent starts from zero and must read the context again, so it costs more. Split when at least one of these is true:

1. **Independent check.** Someone who did not make the work reviews it. Worth it before a submission, release, or decision that is hard to undo.
2. **Parallel and independent.** Two or more sizeable pieces share no files and do not need each other's results, such as researching four separate topics.
3. **Heavy reading, small answer.** Going through many files when only the conclusion matters.

Otherwise stay as one agent. On a free or limited plan, ask before splitting. If the platform has no subagents, do the pieces in turn, and for an independent check, re-read the result from the brief as the Reviewer before looking at your own reasoning.

Give each separate agent a complete brief, because it knows nothing else:

- Goal and the question to answer
- Paths of the files to read, including `AGENTS.md` and the context files that matter
- Limits: what not to touch, house rules 3 to 7
- Where to put the output and in what form
- When it is done

Separate agents return findings. The foreman checks them, merges them, and is the only one who writes to `contexts/`.
