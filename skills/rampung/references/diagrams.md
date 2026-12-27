# Diagrams

A diagram answers one question faster than text. If you cannot say which question, write a sentence instead. If it answers three, draw three.

## Contents

1. Ask first
2. Choose the diagram by its question
3. Choose the tool
4. Rules per notation
5. Draw from facts
6. Render, look, fix
7. Deliver

## 1. Ask first

Check the folder for existing diagrams, a course guide, or a brand style, then ask only what is missing:

1. What must the reader understand or decide from it, and who are they?
2. Where will it live: README, Word or PDF, slide, website, whiteboard, print?
3. Is a notation required (UML, BPMN, Chen, crow's foot, C4, a lecturer's style)? The guide wins.
4. Who edits it later, and in what? Offer a tool from section 3 with your reason, and always leave room for a service they already use, an account they pay for, or a connector that is installed.
5. File needed: editable source, PNG, SVG, PDF, or placed in a document
6. Language of labels, colors or black and white

## 2. Choose the diagram by its question

| Question | Diagram | Starter in `assets/diagrams/` |
|---|---|---|
| What are the steps and decisions? | Flowchart | `flowchart.mmd` |
| Who does which step? | Swimlane | `swimlane.mmd` |
| How does this business process run formally? | BPMN | See section 4 |
| Who can do what with the system? | Use case | `usecase.mmd` |
| Who sends what to whom, in what order? | Sequence | `sequence.mmd` |
| What states can one thing be in? | State | `state.mmd` |
| What data exists and how is it related? | ERD | `erd.mmd` |
| What are the classes or types? | Class | `class.mmd` |
| Where does data come from, go to, and rest? | Data flow diagram (DFD) | `dfd.mmd` |
| What is the system made of, and what is outside? | C4 context or container | `c4-container.mmd` |
| Where does it run? | Deployment or cloud architecture | `deployment.mmd` |
| How are facts and dimensions arranged? | Star or snowflake schema | `star-schema.mmd` |
| How does raw data become a result? | Pipeline or lineage | `flowchart.mmd`, left to right |
| How does a user move between screens? | User flow, sitemap | `flowchart.mmd` |
| What does the customer do and feel? | Journey map | `journey.mmd` |
| When does each part happen? | Gantt, timeline | `gantt.mmd` |
| Why does the problem happen? | Fishbone | `fishbone.mmd` |
| How do ideas branch? | Mind map | `mindmap.mmd` |
| Who reports to whom? | Organization chart | `flowchart.mmd`, top down |
| How do the study's concepts or steps connect? | Research framework, method flow | `flowchart.mmd` |

Tables often beat diagrams for RACI, SWOT, comparisons, and business model canvas. Numbers over time or by category are charts, not diagrams.

A system report commonly needs: use case, one main process, sequence for the hard part, ERD, and architecture. Suggest that set and let the user cut it.

## 3. Choose the tool

| Tool | Strong at | Mind |
|---|---|---|
| Mermaid | Most types, text next to the work, shown by GitHub and many editors | The place that shows it may run an older version, see below |
| draw.io | Free hand editing, BPMN, cloud and network shapes, exact placement | Official plugins and an MCP server exist. The hosted server receives the diagram |
| PlantUML | Full UML, activity and component diagrams | Needs Java, or a server |
| D2 | Clean automatic layout for architecture | Needs its own program |
| Graphviz | Large dependency graphs | Layout only, no notation |
| dbdiagram (DBML), or the database tool's own ERD | ERD from a schema, SQL export | Online service |
| Structurizr | Consistent C4 set from one model | Only for C4 |
| bpmn.io | Standard BPMN files | Only for BPMN |
| Excalidraw, FigJam, Miro, Whimsical | Workshops and early ideas | Not for formal notation |
| Lucidchart, Visio, Visual Paradigm, StarUML, Figma, Canva | When the team, client, or course already uses it | Account or license |

**Default:** Mermaid for anything kept as text or in a repository. draw.io when the user wants to drag boxes, needs BPMN, or needs exact placement. Say why, then let them choose.

**Older Mermaid.** GitHub, editors, and note apps update at their own pace. Use case exists only from version 12, and the names without `-beta` for use case and swimlane only from version 13, so the starters keep `-beta`. If a type is not recognized: for use case take `usecase-classic.mmd`, for swimlane use a flowchart with one `subgraph` per actor, or ship an image next to the source. Check the current list at mermaid.js.org before saying a type is missing.

If the chosen service has a connector, plugin, or skill, use it. If not, produce a file it can import (Mermaid, `.drawio`, `.bpmn`, DBML, SQL, SVG) or exact drawing instructions. Sending a diagram of internal systems to an online service needs the user's yes.

## 4. Rules per notation

**Flowchart.** One start, at least one end. Rounded for start and end, rectangle for a step, diamond for a question, parallelogram for input and output. Every exit of a diamond carries its answer. Steps start with a verb. No step without a way out.

**Swimlane.** One lane per actor, not per person's name. Each step in the lane of whoever does it. A handover crosses a lane once.

**BPMN.** Pool per organization, lane per role. Sequence flow stays inside a pool, message flow goes between pools. Gateways are typed (exclusive, parallel, inclusive, event), and what splits must join. Events: start, intermediate, end. Mermaid has no BPMN, so use bpmn.io or draw.io.

**Use case.** Actor is a role or outside system. A use case is a goal with a verb ("Borrow a book"), not a button. Everything inside the boundary belongs to the system. `include` is always done, and points from the base to the included case. `extend` happens sometimes, and points from the extra to the base.

**Sequence.** Time runs down. Call, then reply. Show the failure path that matters with `alt`. More than about seven participants means two diagrams.

**State.** States are nouns or adjectives ("Paid"), transitions are events ("pay"). Mark start and end. Look for a state that cannot be left.

**ERD.** Say the level. *Conceptual:* entities and relations, no keys. *Logical:* attributes, primary and foreign keys, many-to-many solved with a joining table. *Physical:* real table and column names, types, nullability. Read each line aloud both ways to test cardinality: "one member has zero or many loans, one loan belongs to exactly one member". Chen notation (rectangle, diamond, oval) and crow's foot do not mix.

**DFD.** Four symbols: external entity, process, data store, flow. Level 0 has one process and no stores. Lower levels keep the same outside flows as their parent. Every process has input and output. Data never moves store to store or entity to entity without a process. A flow is a noun ("loan request"), a process is numbered with a verb. It shows no order and no decisions.

**C4.** One level per diagram: context, container, component. Each box has name, type or technology, and one line of purpose. Arrows say what for, and by which protocol.

**Class.** Show only members that matter to the point. Choose between association, aggregation, composition, inheritance, and dependency on purpose.

**Star schema.** Fact in the middle with its grain written, dimensions around it, foreign keys shown, measures marked.

**Gantt.** Real dates, dependencies, milestones, buffer before the deadline.

**Fishbone.** The effect is a measured problem. Bones are causes with evidence, and guesses are marked as guesses.

## 5. Draw from facts

- Existing system: read the schema, routes, code, configuration, or the interview, then draw. Mark what you assumed.
- Planned system: draw from the approved requirements. The same names appear in the text, diagram, database, and code.
- Existing process and planned process are two diagrams, labeled as such.
- After a change in the system, update the diagram in the same task.

## 6. Render, look, fix

1. Copy the starter, keep the notation, replace the content.
2. Keep the source as `docs/diagrams/NN-name.<ext>`, and the image beside it with the same name.
3. Render with `scripts/diagram.py <file>`. Run `scripts/diagram.py --tools` first to see what is installed. Ask before installing a renderer.
4. Open the image and look. Check: text cut or overlapping, crossed lines, arrow direction, missing labels, spelling, size when printed.
5. More than about fifteen boxes: split into an overview and details.
6. Left to right suits wide pages and slides, top down suits portrait pages.
7. Color means something and has a key, or is not used. It must survive black and white print and color blindness.

If nothing can render here, give the source and the exact place to paste it, and say that you have not seen it rendered.

## 7. Deliver

- Editable source and the image. Vector (SVG or PDF) for print, PNG at double size for Word and slides.
- In a document: caption, mention in the text, two or three sentences on what to notice, source if adapted (`documents.md`).
- On a website or README: a text alternative that says what the diagram shows.
