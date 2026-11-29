# Herald — report a finished work item in plain words

Herald holds `item-report`, an optional Agent Skill: when an agent finishes a work item (a feature, a fix, a milestone step), it makes the agent report the result with eight numbered questions, each answered in plain words in a line or two.

> **Status: skill written, not released.** `skills/item-report/SKILL.md` holds the rules. It is not yet wired into `mao-setup`, and nothing here is tagged or released.

## What it does

It answers eight numbered questions about the finished item, from what it does to how it was tested and what broke, and keeps confirmed results apart from assumptions. The questions and rules live in one place, [`skills/item-report/SKILL.md`](skills/item-report/SKILL.md); the path through them is drawn in [flow-map.md](flow-map.md).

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
