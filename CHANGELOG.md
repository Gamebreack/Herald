# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html); see CONTRIBUTING.md (Releasing).

## [Unreleased]

### Added
- Repository scaffold.
- The `item-report` skill: eight numbered plain-word questions for reporting a finished work item, with honesty and style rules and an example.
- Validator content check `questions`: the skill lists eight bold questions numbered 1 to 8 in order, with tests that prove it fails.

### Changed
- README links to the skill instead of copying the questions.
- The skill no longer names companion skills; it follows a progress block or an unattended-session queue only if the session already uses one.
- `flow-map.md` stamp points at the commit that contains the skill.
