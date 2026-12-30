# Doing a study

For a thesis, paper, evaluation, or any work that claims to have found something out. Finding and checking sources is in `sources.md`, the written form in `documents.md`, model building in `fields.md`.

The course guide and the supervisor outrank this module. Bring them options with reasons, because the user has to defend the choice.

## Contents

1. From topic to question
2. Literature review
3. Choose the design
4. Who or what is studied
5. Instruments
6. Analysis
7. Ethics and data
8. Reading the result

## 1. From topic to question

1. Write the problem with evidence that it exists: a number, a case, a complaint, a gap in earlier work.
2. Turn it into one to three questions that data could answer. "How good is the system" cannot be answered. "Do cashiers finish a sale faster with it than with the old form" can.
3. Test each question: can this user reach the data, in this time, with this skill? A smaller question answered well beats a large one left open.
4. Write what result would answer it either way. If every possible result means "yes", it is not a question yet.

Then fill the thread table and show it before any chapter is written. An empty cell is the next thing to solve.

| Question | Data needed | From whom or where | Method | What the answer looks like |
|---|---|---|---|---|

## 2. Literature review

A review compares, it does not retell. Paragraphs that run "A (2020) found, B (2021) found" are notes, not a review.

**Matrix first.** One row per source that has been read in full, in `docs/LITERATURE.md` or a spreadsheet:

| Key | Question | Setting and data | Method | Main result, with page | Limits | Use to us |
|---|---|---|---|---|---|---|

Fill it from the paper itself. Write "not stated" where the paper is silent, since that is a finding too.

**Then read down the columns:** where do results agree, where do they clash, and does the setting or method explain the clash? What has nobody tried: a group, a place, a kind of data, a comparison?

**Then write by theme,** each paragraph opening with what the group of studies shows together and using single studies as evidence.

**State the gap carefully.** "In the 24 papers found with these searches, none used..." is a claim the user can defend. "No one has ever studied this" is not. A missing study is only a gap worth filling if someone needs the answer.

A systematic review follows a protocol written beforehand and reports by PRISMA 2020: get the current checklist and flow diagram from prisma-statement.org.

## 3. Choose the design

| The question asks | Design to consider | Weak spot to plan for |
|---|---|---|
| How much, how many, what is common | Survey, analysis of existing records | Who did not answer or is not recorded |
| Do these go together | Correlation, regression | Shows no cause by itself |
| Does this cause that | Experiment with random groups | Hard to arrange, may not match real life |
| The same, but groups already exist | Quasi-experiment with a comparison group and a before measure | Groups differed from the start |
| How do people experience it, why | Interviews, observation, case study | Depends on the researcher's reading |
| Does the thing we built work | Design science, or build and evaluate against a baseline | Testing only that it runs |
| Is it usable | Task-based test with real users, plus a known questionnaire | Friends as testers |
| Which model or algorithm is better | Benchmark with the same data, folds, and metric | Tuning one and not the others |

Offer two that fit, with cost and risk. Mixed methods is two studies' work: suggest it only when one part answers what the other cannot.

For a system thesis, functional testing shows that it was built right. It does not answer whether the problem got smaller, so plan one measure for that as well.

## 4. Who or what is studied

- Name the population, then how the sample is drawn from it. A convenience sample is allowed when it is called that and conclusions stay within it.
- **Size for a comparison or relation:** power analysis with an effect size taken from earlier studies or the smallest effect that matters, for example in G*Power. **For estimating a share or average:** from the margin of error wanted. **For interviews:** plan a range, continue until new interviews stop adding themes, and report how that was judged.
- The Slovin formula only fits estimating a share, and assumes about 95% confidence and a 50% share. If the guide or supervisor asks for it, use it and say what it assumes.
- Count and report everyone lost on the way: invited, answered, excluded and why.

## 5. Instruments

- Look for a tested instrument first. Cite it, check its license, and report how it was adapted. For a translation: translate, have another person translate it back, compare, try it on a few people.
- One idea per question, in the respondent's words, with answer choices that cover every case and do not overlap. No question that hints at the wanted answer.
- Each question belongs to a variable, and each variable to a research question. Remove those that belong to none.
- Have experts judge the content, then pilot it with people like the respondents, before the real round.
- **Validity** is whether it measures the right thing, **reliability** whether it does so steadily. Report both with the test used. Cronbach's alpha is about consistency between items and does not prove validity.
- **Interview guide:** open questions from easy to sensitive, follow-ups such as "can you give an example", and permission to record.

## 6. Analysis

Write the plan before seeing the results: which test, for which question, and which level counts as evidence. What is added later is reported as exploratory.

| Purpose | Data | Usual test | When its conditions fail |
|---|---|---|---|
| Two separate groups | Numeric | Welch's t-test | Mann-Whitney |
| Same people twice | Numeric | Paired t-test | Wilcoxon signed-rank |
| Three or more groups | Numeric | ANOVA, then corrected pairs | Kruskal-Wallis |
| Two categories related | Counts | Chi-square | Fisher's exact |
| Two numbers related | Numeric | Pearson | Spearman |
| Predict a number | Mixed | Linear regression | Look at the residuals first |
| Predict yes or no | Mixed | Logistic regression | |
| Answers nested in classes or repeated | Any | Mixed model | Bring a statistician |

- Check each test's conditions with a plot as well as a test, and write down what was found.
- Run it in code or a statistics program and keep the script and output. Never calculate or recall a statistic by hand in the text.
- Report the effect size and its confidence interval beside the p-value. Many tests at once need a correction.
- "Not significant" means the data could not show a difference. It does not mean there is none.
- Single Likert items are ordinal. Averages of a tested scale are commonly treated as numeric: follow the field and say so.

**Qualitative:** transcribe, read everything, code in small units, group codes into themes, go back to the data to test each theme, look on purpose for cases that do not fit. Keep a codebook. Quotes are exact and carry a participant code. An AI may suggest codes, but the user reads the transcripts and decides, and its use is reported.

## 7. Ethics and data

- Ask early whether the institution needs ethical approval. It usually has to come before collection and cannot be added afterwards.
- People taking part know the purpose, what is recorded, who sees it, and that they can stop. Keep the consent. Children need a guardian's consent as well.
- Collect only what the questions need. Replace names with codes, and keep the key apart from the data. Personal data follows the law of the place, in Indonesia UU 27/2022 on personal data protection.
- Scraped or company data: check the terms and get written permission.
- Interview or respondent data goes to an outside AI service only if the consent covers it.
- Data, answers, quotes, and test results come only from real collection. When data is missing, offer honest ways out: a smaller question, public data, more time, or a simulation that is called a simulation.

## 8. Reading the result

- Answer each question in order, with its evidence, before discussing anything else.
- Compare with the matrix: which earlier studies agree, which do not, and what could explain it.
- An unexpected or empty result is a result. Report it as found.
- Limits are specific: which conclusion is weakened, by what, in which direction. "Limited time" is not a limit of the findings.
- Match the verb to the design: only an experiment lets you write "causes" or "increases".
- Prepare for the examiner: why this method and not the other, why this sample, what would change the conclusion.
