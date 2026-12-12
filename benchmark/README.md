# What PipesHub adds to Claude: a reproducible benchmark

We asked Claude 16 questions an employee might ask about their company. We ran them in five setups at two sizes of document set and measured whether each answer was right, what it cost, and how long it took.

![Cost per question, 500 PDF and Word files](cost-chart.png)

## Results (11 December 2026)

Claude Sonnet 5.5 in Claude Code 2.1.345. Each setup that uses tools ran every question twice (32 runs); the paste-everything setup ran each question once (16 runs).

| Setup | Documents | Answerable questions correct | "Not in the documents" correct | Mean cost | Mean time | Slowest tenth |
| --- | --- | --- | --- | --- | --- | --- |
| Claude alone | none | 0 / 26 | 6 / 6 | $0.006 | 3.7 s | 4.0 s |
| Folder + file search | 120 text | 25 / 26 ¹ | 6 / 6 | $0.015 | 5.2 s | 7.5 s |
| Claude + PipesHub | 120 text | 26 / 26 | 6 / 6 | $0.025 | 6.7 s | 8.6 s |
| Claude + PipesHub plugin | 120 text | 26 / 26 | 6 / 6 | $0.024 | 6.3 s | 7.8 s |
| Paste all documents | 120 text | 13 / 13 | 3 / 3 | $0.218 | 2.5 s | 3.3 s |
| Folder + file search | 500 PDF/Word | 26 / 26 | 6 / 6 | $0.040 | 12.0 s | 20.9 s |
| **Claude + PipesHub** | 500 PDF/Word | **26 / 26** | **6 / 6** | **$0.024** | **7.2 s** | 9.2 s |
| Claude + PipesHub plugin | 500 PDF/Word | 26 / 26 | 6 / 6 | $0.027 | 7.2 s | 11.0 s |
| Paste all documents | 500 text | 13 / 13 | 3 / 3 | $0.953 | 7.3 s | 11.6 s |

¹ One run answered the meal-allowance question from another company's travel policy in the folder and never found Quillfeather's. We graded it wrong.

What we take from it:

- **Without company access, Claude can't answer company questions.** It correctly declined the ones it couldn't know; it never made an answer up.
- **With PipesHub, Claude answered every question correctly and cited its sources.** It used the current policy where a superseded version existed, and it said "not found" when the documents didn't have the answer.
- **PipesHub's cost and speed stayed flat as the documents grew** from 120 text files to 500 PDF and Word files. Folder search got 2.7 times more expensive and more than twice as slow. Pasting everything got 4.4 times more expensive, reaching about 39 times PipesHub's cost.
- **If every document already sits as plain text in one folder on your disk,** Claude Code's own file search is nearly as accurate and slightly cheaper. PipesHub is built for knowledge that lives in apps such as Slack, Jira, Confluence and Drive, behind each person's permissions, for people who don't have a local copy.

Costs are the API-equivalent figures Claude Code reports. They don't include PipesHub's own subscription or indexing. The documents are synthetic, and the sample is small, so treat the numbers as directional. Every run, with its answer, grade, cost, time and tool calls, is in [`results-2026-12-11/runs.json`](results-2026-12-11/runs.json).

## The test set

- **Documents.** [`make_corpus.py`](make_corpus.py) generates a fictional company, *Quillfeather Logistics*.
  - 20 key documents.
  - Deliberate traps: a superseded travel policy next to the current one, another company's travel policy, last year's team directory, an unapproved draft, and meeting notes that float other numbers.
  - Filler documents with overlapping vocabulary.
  - Two sizes: 120 documents as Markdown (`N=100` filler), and 500 documents converted alternately to PDF and Word, about half each (`N=480` filler). Each folder also holds the other company's policy, so they contain 121 and 501 files; the labels "121 text" and "500 PDF/Word" in `runs.json` and `overrides.json` refer to these two sets.
- **Questions.** [`questions.json`](questions.json):
  - 4 look-ups where an outdated version exists;
  - 3 simple look-ups;
  - 6 questions that need two or three documents;
  - 3 questions whose answers are not in the documents.
- **Grading.** [`grade.py`](grade.py) checks each answer for the required facts, including that policy answers cite the current version, and flags answers that also mention an outdated value. We read every flagged answer, and every "not found" answer, by hand; our verdicts are in [`overrides.json`](overrides.json). All flagged answers named the current value and explained that the old one was superseded, except the one folder-search run noted above.

## Run it yourself

You need Claude Code (signed in), Python 3, LibreOffice (for PDF and Word files), and a PipesHub account with a read-only personal access token.

```bash
# 1. Generate the documents (Markdown), and a PDF/Word copy
OUT=corpus N=480 python3 make_corpus.py
python3 md2html.py corpus html
mkdir office
# alternate formats by sorted file name: 1st PDF, 2nd Word, 3rd PDF, ...
ls html/*.html | sort | awk 'NR % 2 == 1' | xargs soffice --headless --convert-to pdf --outdir office
ls html/*.html | sort | awk 'NR % 2 == 0' | xargs soffice --headless --convert-to "docx:MS Word 2007 XML" --outdir office

# 2. Upload the PDF and Word files to a PipesHub collection, then wait until indexing finishes

# 3. Run and grade
export PIPESHUB_URL=https://app.pipeshub.com PIPESHUB_TOKEN=...
python3 run.py --docs office --text corpus --setups alone,files,pipeshub,plugin --reps 2
python3 run.py --docs office --text corpus --setups pasted --reps 1
python3 grade.py            # then read the "check" answers and record verdicts in overrides.json
```

`run.py` keeps Claude Code settings and hooks (yours and any inside the documents folder) and your claude.ai connectors out of every run. Each setup sees only its own tools. It refuses to resume into a results folder from a different model, question set or document set.

To re-grade the published runs without running anything: `python3 grade.py --archive results-2026-12-11/runs.json`. `overrides.json` holds our hand-review verdicts.
