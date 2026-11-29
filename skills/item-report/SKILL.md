---
name: item-report
description: "Report a finished work item in eight numbered plain-word questions. Use when a work item, feature, fix or milestone step is finished and its result must be reported to the operator."
---

# Item report

Report a finished work item so the operator can read it in under a minute and trust it. Answer eight numbered questions, in order, each in plain words, in a line or two. Put the bottom line first.

## 1. When to use

Load this when you finish any work item, feature, fix or milestone step and are about to tell the operator. Do not use it for progress chatter in the middle of a task.

## 2. The eight questions

Number the answers 1 to 8. Do not skip one; if it does not apply, say so in a few words.

1. **Which step of the product is this?** Name where the item sits in the product or plan (the stage, milestone or area), not the file you edited.
2. **What does it do?** Say what the item does for the user or the system, in plain words.
3. **What did you do?** Say what you changed or built, briefly. Name code identifiers and paths only if the operator needs them; otherwise put them in a short appendix.
4. **What is the expected behavior?** Say what should happen when it works, as the operator would see it.
5. **Did we accomplish it?** Answer yes, no or partly first, then one line of why. Compare the result to question 4.
6. **How did you test to validate the behavior?** Explain what the tests prove, in plain words. A list of commands alone is not an answer. If you broke the code on purpose and a test caught it (a mutation check), say so. If you did not, say plainly that no mutation check was done.
7. **Did something break?** Say what broke, was found broken, or was flagged by a review, and whether it is fixed. Say "nothing broke" only if you checked.
8. **If so, is there an automated test so it cannot regress?** For each break in question 7, say whether an automated test now covers it. Say "no test yet" when that is the case. If nothing broke, say "not applicable".

## 3. Honesty rules

- Separate confirmed results from assumptions. Label each one.
- Never claim a test passed or a check ran without evidence you saw in this work.
- "Not tested" and "unknown" are valid answers. Use them instead of guessing.
- Report review findings as they were, including the ones you did not fix.

## 4. Style

- Short. Bottom line first. No walls of text. If the operator asks for a "tldr", give one or two lines.
- Plain words. Keep code identifiers and paths out of the answers unless needed, or move them to a short appendix at the end.
- No analogies and no decoration, unless the operator asks for one.
- If the session already ends messages with a progress block, end the report with it too.
- If the session is running unattended, deliver the report as usual, keep it short, and do not stop to wait for an answer; record anything that needs the operator where the session already collects such items, and keep going.
- When you must ask the operator directly, ask one question at a time, with a brief explanation first.

## 5. Example

Invented item: add CSV export to the reports page.

> **Bottom line: done and tested; one bug found and fixed, covered by a test.**
>
> 1. Step: reporting, the export milestone.
> 2. It lets a user download the current report as a CSV file.
> 3. I added an export button and a function that writes the rows to CSV.
> 4. Clicking the button downloads a file with the same rows the page shows, with a header line.
> 5. Yes. The file matches the page in both test runs.
> 6. Automated tests export a small report and check the header and every row; they also check an empty report gives only the header. I removed the quoting step on purpose and the comma test failed, so the tests catch that bug. I did not test large reports.
> 7. Yes. Names containing commas split into two columns. Fixed.
> 8. Yes. A test now exports a name with a comma and checks it stays in one column.

## 6. What this skill is not

- Not a changelog. It reports one finished item to the operator, not the project's history.
- Not a verification step. It reports the evidence you have; it does not replace an independent check, and it does not run one.
