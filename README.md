# Herald — report a finished work item in plain words

Herald holds `item-report`, an optional Agent Skill: when an agent finishes a work item (a feature, a fix, a milestone step), it makes the agent report the result with eight numbered questions, each answered in plain words in a line or two.

> **Status: skill written, not released.** `skills/item-report/SKILL.md` holds the rules. It is not yet wired into `mao-setup`, and nothing here is tagged or released.

## What it does

1. Which step of the product is this?
2. What does it do?
3. What did you do?
4. What is the expected behavior?
5. Did we accomplish it?
6. How did you test to validate the behavior? What the tests prove, in plain words, including mutation checks (the code was broken on purpose and a test caught it). A list of commands alone is not an answer.
7. Did something break, including what reviews found?
8. If so, is there an automated test so it cannot regress?

The skill also sets the style: short, bottom line first, confirmed results kept apart from assumptions, "not tested" and "unknown" allowed as answers. The path through these parts is drawn in [flow-map.md](flow-map.md).

## Install

The skill follows the [Agent Skills](https://agentskills.io) format: a folder with a `SKILL.md`. Copy `skills/item-report/` into the skills folder your host discovers skills from.

### With MAO

Planned: [multi-agent-orchestration](https://github.com/Gamebreack/multi-agent-orchestration) (MAO) `mao-setup` will offer the skill as an optional y/N install, like its other optional skills. This is not wired into `mao-setup` yet, so use the manual copy above.

## Repository layout

| Path | What |
|---|---|
| `skills/item-report/SKILL.md` | the skill |
| `scripts/validate.py`, `tests/` | standard-library validator and its tests |
| `flow-map.md` | the flow, three diagrams |

## Contributing, security, license

[CONTRIBUTING.md](CONTRIBUTING.md) covers checks, hooks, versioning and releases; changes are listed in [CHANGELOG.md](CHANGELOG.md). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md). Licensed under [MIT](LICENSE).
