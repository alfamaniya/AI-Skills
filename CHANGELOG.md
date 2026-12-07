# Changelog

All notable repository changes are recorded here.

## 2026-12-07

- Add a read-only Python Skill Validator with unit tests and a pinned development dependency range for PyYAML.
- Add a GitHub Actions workflow to run validator unit tests and validate repository skills on pushes and pull requests to `main`, with manual dispatch support.
- Record the first successful automated validation run in the test results.
- Refine `skill-creator` with clearer scope decisions, critical-requirement handling, audit severity, test evidence, and publication safeguards.
- Add `skill-creator` references for quality criteria and standardized test reports.
- Add the tested `meeting-notes-summarizer` skill, including safeguards for conflicting information, relative dates, multiple meetings, sensitive content, and unsupported priorities.
- Add a repository-level record of manual test scenarios, outcomes, and known limitations.
- Update the README with both skills, the canonical repository layout, and the repository maintenance policy.
- Initialize the AI-Skills repository structure, reusable skill template, quality checklist, and platform compatibility documentation.
