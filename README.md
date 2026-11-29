# Herald — report a finished work item in plain words

Herald holds `item-report`, an optional Agent Skill: when an agent finishes a work item (a feature, a fix, a milestone step), it makes the agent report the result with eight numbered questions, each answered in plain words in a line or two.

> **Status: stub / work in progress.** The skill's rules are not written yet; `skills/item-report/SKILL.md` is a placeholder. Nothing here is released.

## What it will do

1. Which step of the product is this?
2. What does it do?
3. What was done?
4. What is the expected behavior?
5. Was it accomplished?
6. How was it tested? What the tests prove, in plain words, including mutation checks (the code was broken on purpose and a test caught it). A list of commands alone is not an answer.
7. Did something break, including what reviews found?
8. If so, is there an automated regression test?

The path through these parts is drawn in [flow-map.md](flow-map.md), with every unwritten part marked as missing.

## Install

Not installable yet. Once written, the skill follows the [Agent Skills](https://agentskills.io) format: a folder with a `SKILL.md`. Put `skills/item-report/` wherever your host discovers skills.

### With MAO

Planned: [multi-agent-orchestration](https://github.com/Gamebreack/multi-agent-orchestration) (MAO) `mao-setup` will offer the skill as an optional y/N install, like its other optional skills. This is not wired into `mao-setup` yet.

## Repository layout

| Path | What |
|---|---|
| `skills/item-report/SKILL.md` | the skill (stub) |
| `scripts/validate.py`, `tests/` | standard-library validator and its tests |
| `flow-map.md` | the intended flow, three diagrams |

## Contributing, security, license

[CONTRIBUTING.md](CONTRIBUTING.md) covers checks, hooks, versioning and releases; changes are listed in [CHANGELOG.md](CHANGELOG.md). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md). Licensed under [MIT](LICENSE).
