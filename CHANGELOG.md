# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html); see [CONTRIBUTING.md](CONTRIBUTING.md) (Releasing).

## [Unreleased]

## [0.2.0] - 2026-11-29

### Changed
- **Breaking:** the skill is renamed from `item-report` to `herald` to match the repository (folder `skills/herald/`, invoked as `/herald`). Reinstall or relink it under the new name.

## [0.1.0] - 2026-11-29

First release.

### Added
- **The `item-report` skill:** reports a finished work item in eight numbered plain-word questions, with honesty rules (confirmed versus assumed, "not tested" is a valid answer), style rules and an example.
- **Validator content check `questions`:** the skill lists eight bold questions numbered 1 to 8 in order.
- **Repository tooling:** standard-library validator (frontmatter, links, content check) with tests; pre-commit and push hooks (secret scan, `.env` and home-path guards, doc line limits); a SHA-pinned CI workflow.
- **Docs:** README with a diagram and an abridged sample report, `flow-map.md`, CONTRIBUTING and SECURITY, the MIT LICENSE, and issue and pull request templates.

[Unreleased]: https://github.com/Gamebreack/Herald/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/Gamebreack/Herald/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/Gamebreack/Herald/releases/tag/v0.1.0
