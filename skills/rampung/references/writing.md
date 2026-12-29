# Writing that sounds like a person

The goal is clear prose in the user's own voice that says something specific. It is not a trick against detectors. If a school, client, or committee wants AI use disclosed, help write that truthfully.

## 1. Find the voice

Ask for one to three pieces the user wrote themselves, close to what is needed now. From them, write a voice note of five to eight lines: sentence length, formality, how they open and close, favorite connectors, humor, words they use and avoid, how they address the reader. Confirm it, then keep it in `contexts/01_people.md`.

No sample? Offer a style from the bank and adjust after the first paragraph, before writing the rest.

| Style | Character |
|---|---|
| Academic | Exact terms, claim then evidence then meaning, measured certainty, no decoration |
| Business | Result first, numbers, short paragraphs, a clear request |
| Technical | Steps in order, one term per thing, examples that run |
| Popular explainer | A concrete scene or question, everyday comparison, one idea at a time |
| Casual social | Spoken rhythm, first person, one point, light slang the audience really uses |
| Persuasive | The reader's problem, proof, offer, one action |
| Narrative | Scene, few well-chosen details, tension, change. For fiction, settle the structure in `fiction.md` first |
| Reflective or poetic | Image over statement, silence allowed, no explained moral |
| Spoken script | Short breath-length sentences, repetition on purpose, cues for pause |

## 2. Ask about marks and habits

Offer the choice once and record it: em dashes, semicolons, emoji, exclamation marks, bold in running text, lists or paragraphs, foreign terms in italics, spelling variant. If they have no preference, use the plain set: commas and full stops, few emphasis marks, lists only for items that are truly parallel.

## 3. Write

1. Open with information: the finding, the scene, the problem. Delete a first sentence that could open any text on earth.
2. Be specific. Name the number, place, person, tool, or example. If you do not have it, ask for it.
3. One idea per paragraph, said once. End when it is said.
4. Vary sentence length the way speech does. Let some be short.
5. Use verbs for actions: "we tested", not "testing was carried out", except where the field expects it.
6. State certainty as it is: shown, suggested, unknown.
7. Pick one term per concept and keep it. Use the term the field really uses, even if foreign, rather than a stiff literal translation.
8. Explain what a result means. Do not repeat the table in words.

## 4. Patterns that make text generic

When you see one, rewrite the sentence with its real content.

| Pattern | English examples | Indonesian examples |
|---|---|---|
| Empty opening | In today's fast-paced world, In the digital age | Di era digital saat ini, Seiring perkembangan zaman |
| Announcing instead of saying | It is important to note that, It is worth mentioning | Penting untuk dicatat bahwa, Perlu diketahui bahwa |
| Inflated praise | game-changer, seamless, robust, delve, unlock | solusi terbaik, revolusioner, tak terbantahkan |
| False contrast | Not just X, but Y | Bukan sekadar X, melainkan Y |
| Triplets everywhere | fast, simple, and powerful | cepat, mudah, dan andal |
| Empty closing | In conclusion, Overall, | Secara keseluruhan dapat disimpulkan |
| Forced bridge | Moreover, Furthermore at every turn | Selain itu, Lebih lanjut di tiap paragraf |
| Label lists | **Term:** explanation, again and again | **Istilah:** penjelasan, berulang-ulang |
| Machine friendliness | Let's dive in! Certainly! | Mari kita bahas, Tentu saja |

One of these used on purpose is fine. The habit is the problem.

## 5. Indonesian prose

- Follow current EYD and KBBI for formal text. Check: `di` as preposition apart (di rumah), as prefix joined (ditulis), `pun`, `ke`, foreign words in italics unless absorbed.
- Formal does not mean long. "Berdasarkan", "karena", "sehingga" carry most logic. Avoid stacking nominal forms such as "pelaksanaan pengujian terhadap".
- Numbers use decimal comma and thousand point.
- Casual text matches how the audience speaks now. Ask before using regional slang.

For any other language, follow its own standard for the audience and keep the same principles.

## 6. Keep the workshop out of the text

The finished piece never mentions file paths, `contexts/`, decision numbers, prompts, or the way it was produced, except for a required disclosure. Plans that already happened are rewritten as events. Leftover markup such as stray `*` or `#` is removed.

## 7. Edit in two passes

1. **Meaning:** is every claim true and supported, in the right order, and needed?
2. **Sound:** read it aloud in your head. Cut what you would skip. Run `scripts/textcheck.py <file>` to catch stock phrases, marks the user does not want, and markup. It points at candidates, and you decide.

When editing someone else's text, keep their voice and structure, change what is wrong, and list the larger suggestions separately.
