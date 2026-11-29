# Herald — report a finished work item in plain words

[![Latest release](https://img.shields.io/github/v/release/Gamebreack/Herald)](https://github.com/Gamebreack/Herald/releases)
[![License: MIT](https://img.shields.io/github/license/Gamebreack/Herald)](LICENSE)
[![Validate](https://github.com/Gamebreack/Herald/actions/workflows/validate.yml/badge.svg)](https://github.com/Gamebreack/Herald/actions/workflows/validate.yml)

Herald holds `item-report`, an optional Agent Skill. Agents tend to say "done" with a wall of text or a list of commands. This skill makes every finished item (a feature, a fix, a milestone step) readable in under a minute, and honest about what was tested and what was only assumed.

## What you get

- **A report you can read fast**: the bottom line first, then short answers in plain words.
- **The same shape every time**, so you know where to look and what is missing.
- **Honesty about evidence**: confirmed results are kept apart from assumptions, and "not tested" is an accepted answer.
- **Tests explained, not listed**: the report says what the tests prove, and whether anyone checked that they can fail.
- **Breakages stay visible**: what broke, whether it is fixed, and whether a test now guards it.
- **Portable**: plain Markdown instructions. No runner, no required host, model or service.

## What a report looks like

A sample, abridged to three answers; the full report has eight. See the [complete example](skills/item-report/SKILL.md#5-example) and the [questions](skills/item-report/SKILL.md#2-the-eight-questions) in the skill.

> **Bottom line: done and tested; one bug found and fixed, covered by a test.**
>
> 2. It lets a user download the current report as a CSV file.
> 5. Yes. The file matches the page in both test runs.
> 6. Automated tests export a small report and check the header and every row. I removed the quoting step on purpose and the comma test failed, so the tests catch that bug. I did not test large reports.
>
> …

## How it works

Solid lines are the main path. Full flow, checked against the skill: [flow-map.md](flow-map.md).

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, sans-serif","fontSize":"15px","primaryTextColor":"#1b221e","lineColor":"#8a968f","clusterBkg":"transparent","clusterBorder":"#b7c0ba","titleColor":"#5d6962","edgeLabelBackground":"#ffffff"},"flowchart":{"curve":"basis","nodeSpacing":22,"rankSpacing":30,"padding":14,"htmlLabels":true}}}%%
flowchart LR
    I["<b>Item finished</b><br/>feature, fix, step"]
    E["<b>Evidence</b><br/>gathered by the agent"]
    Q["<b>Eight answers</b><br/>plain words, in order"]
    H["<b>Honesty check</b><br/>confirmed vs assumed"]
    R["<b>Short report</b><br/>bottom line first"]

    I --> E
    E --> Q
    Q --> H
    H --> R

    classDef p1 fill:#dbe8f6,stroke:#4a7fb5,color:#1b221e
    classDef p2 fill:#fbefd2,stroke:#c3962c,color:#1b221e
    classDef p3 fill:#d8eee2,stroke:#3f8f68,color:#1b221e
    classDef p4 fill:#e7def4,stroke:#7a5aa6,color:#1b221e
    class I,E p1
    class Q p2
    class H p3
    class R p4
```

## Install

Herald follows the [Agent Skills](https://agentskills.io) format: a folder with a `SKILL.md`. Copy `skills/item-report/` into the skills folder your host discovers skills from, or give `SKILL.md` to an agent directly.

```bash
git clone https://github.com/Gamebreack/Herald.git
# then copy or symlink Herald/skills/item-report into your host's skills directory
```

### With MAO

Once [PR #17](https://github.com/Gamebreack/multi-agent-orchestration/pull/17) in [multi-agent-orchestration](https://github.com/Gamebreack/multi-agent-orchestration) (MAO) is merged, `mao-setup` will offer the skill as an optional y/N install, like its other optional skills. Until then, copy it by hand as above.

It pairs well with `session-modes` ([Janus](https://github.com/Gamebreack/Janus)) and `progress-display` ([Abacus](https://github.com/Gamebreack/Abacus)), but needs neither.

## Usage

The skill loads when an agent finishes a work item and is about to tell you the result. You can also ask for it directly, or ask for a "tldr" to get one or two lines.

> Use item-report to report the finished item.

Exact behavior, rules and style live in one place: [SKILL.md](skills/item-report/SKILL.md).

## What it is not

Not a changelog, and not a verification step. It reports the evidence the agent has; it does not replace an independent check.

## Repository layout

| Path | What |
|---|---|
| `skills/item-report/SKILL.md` | the skill |
| `scripts/validate.py`, `tests/` | standard-library validator and its tests |
| `flow-map.md` | the flow, three diagrams |

## Contributing, security, license

[CONTRIBUTING.md](CONTRIBUTING.md) covers checks, hooks, versioning and releases; changes are listed in [CHANGELOG.md](CHANGELOG.md). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md). Licensed under [MIT](LICENSE).
