# AI-Skills

A practical, version-controlled library of reusable Agent Skills for software development and general-purpose AI workflows.

The repository is designed around the open Agent Skills format. Its canonical skill location is `.agents/skills/`, which is recognized by Codex in repository-scoped workflows. Skills are kept portable where possible; platform-specific setup instructions live separately from the skill itself.

## Goals

- Build reliable skills for GitHub-based software development.
- Maintain reusable skills that can be shared across compatible AI agents.
- Keep instructions, platform integration, and executable tools clearly separated.
- Review and test every skill before treating it as stable.
- Keep the library usable with free-tier AI tools through manual file sharing when native skill loading is unavailable.

## Repository layout

```text
AI-Skills/
├── .agents/
│   └── skills/
│       ├── skill-creator/
│       │   ├── SKILL.md
│       │   └── references/
│       │       ├── QUALITY-CRITERIA.md
│       │       └── TEST-REPORT-TEMPLATE.md
│       ├── meeting-notes-summarizer/
│       │   └── SKILL.md
│       └── website-structure-builder/
│           └── SKILL.md
├── .github/
│   └── workflows/
│       └── validate-skills.yml
├── docs/
│   ├── BEHAVIORAL-TEST-PLAN.md
│   ├── PLATFORM-COMPATIBILITY.md
│   └── SKILL-TEST-RESULTS.md
├── scripts/
│   └── validate_skills.py
├── standards/
│   └── QUALITY-CHECKLIST.md
├── templates/
│   └── SKILL-TEMPLATE.md
├── tests/
│   └── test_validator.py
├── requirements-dev.txt
├── README.md
└── CHANGELOG.md
```

## Available skills

- **[skill-creator](.agents/skills/skill-creator/SKILL.md)** — designs, audits, tests, and improves focused, reusable Agent Skills. Its supporting references define review criteria and a consistent test-report format.
- **[meeting-notes-summarizer](.agents/skills/meeting-notes-summarizer/SKILL.md)** — converts meeting notes or transcripts into faithful summaries, confirmed decisions, action items, and open questions while preserving uncertainty and avoiding invented priorities.
- **[website-structure-builder](.agents/skills/website-structure-builder/SKILL.md)** — plans and builds static websites using only HTML, CSS, and vanilla JavaScript. It requires a complete folder/file plan in the project README before implementation, then creates and verifies one file at a time with a visible progress checklist. Every task response must end with a specific question identifying the proposed next step, without interrupting already-authorized routine work or bypassing safety approvals. Frameworks, dependencies, and build tools are outside this skill's current scope.

## Behavioral testing

- [Behavioral Test Plan](docs/BEHAVIORAL-TEST-PLAN.md) provides repeatable manual regression prompts and pass criteria for the current skills. These tests require an actual AI host and are not run by GitHub Actions. The current `website-structure-builder` manual suite has 5 evaluated cases (WSB-01 through WSB-05). WSB-01 through WSB-04 are qualified passes. WSB-05 initially failed because the AI deleted a temporary duplicate fixture without approval; after the skill's approval rules were strengthened, a corrective retest passed the approval-boundary check: the fixture remained on a review branch while the AI requested explicit approval for its exact deletion. Deletion after approval remains untested. The original failure and corrective retest are both recorded in [Skill Test Results](docs/SKILL-TEST-RESULTS.md). Results and evidence limitations are recorded in [Skill Test Results](docs/SKILL-TEST-RESULTS.md). Coverage includes README-first incremental scaffolding, existing-project preservation, explicit read-only audit compliance, broad cleanup requests, and approval for deletion of a specific generated fixture.

## Automated validation

The repository includes a read-only Python validator and a GitHub Actions workflow.

- Structural checks cover skill frontmatter, metadata constraints, folder/name consistency, local Markdown links, and fenced code blocks.
- Advisory quality checks inspect more than heading presence: they also flag empty sections, common placeholder markers, vague directive phrases, and workflow sections without explicit steps. They consider relevant signals in both headings and body text and ignore quoted anti-pattern examples. Existing scope, inputs/outputs, boundary, and test/verification signals remain in place.
- These checks are conservative heuristics. They cannot judge semantic correctness, resolve contradictions, or prove that a workflow is safe or effective. Suggestions are informational only: they do not change files and do not fail GitHub Actions.
- Unit tests are in `tests/test_validator.py`.
- GitHub Actions runs the unit test suite and validates all skills on pushes and pull requests targeting `main`; it can also be started manually.
- The validator is read-only and does not modify skill files.
- See [the workflow](.github/workflows/validate-skills.yml) and [recorded test results](docs/SKILL-TEST-RESULTS.md).

## How to use this repository

1. Browse `.agents/skills/` and open the skill you need.
2. Read its `SKILL.md` and any referenced resources.
3. Use the skill in an environment that supports Agent Skills, or provide the file contents as instructions in a normal chat when native skill loading is unavailable.
4. Follow the skill's safety, permission, and verification requirements.
5. Check [the recorded test results](docs/SKILL-TEST-RESULTS.md) before treating a skill as validated.

## Source of truth and maintenance

- The `main` branch is the canonical source for skills, documentation, and recorded test status.
- Before continuing work or making changes, inspect the current repository files rather than relying only on previous chat context.
- When a skill changes, update its related documentation and test results; record notable repository changes in the changelog.

## Compatibility

The Agent Skills file format is portable, but automatic discovery, activation, tool access, and execution differ by platform and account. See [Platform Compatibility](docs/PLATFORM-COMPATIBILITY.md). A shared `SKILL.md` does not grant an AI agent access to GitHub or other external services.

## Creating a skill

Start with [the skill template](templates/SKILL-TEMPLATE.md), follow the [quality checklist](standards/QUALITY-CHECKLIST.md), and use [skill-creator](.agents/skills/skill-creator/SKILL.md) when available.

## Language

The repository uses English for canonical skill instructions to maximize portability. Persian explanations may be added where they help the repository owner, without changing required metadata fields.

## License

No license file has been added yet. Until a license is added, do not assume permission to reuse or redistribute repository contents.
