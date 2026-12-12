# Project Lifecycle

## Phase 0 — Intake
Clarify the goal, users, constraints, success measures, supported browsers, hosting/deployment context, and any non-functional requirements. Ask only for missing essentials.

## Phase 1 — Discovery
Perform read-only repository onboarding. Inspect context, tree, Git state, source, docs, workflows, dependencies, tests, security, and deployment. Record unknowns instead of guessing.

## Phase 2 — Assessment and approval
Deliver an initial report and recommended plan. Include scope, architecture implications, task breakdown, dependencies, risks, acceptance criteria, and proposed validation. Wait for approval before structural/code changes.

## Phase 3 — Design
Define information architecture, UI/UX direction, responsive behavior, design tokens, component boundaries, file responsibilities, accessibility requirements, and test strategy. Scale the design system to project complexity.

## Phase 4 — Implementation
Work in small coherent units. Preserve existing user changes. Keep diffs focused. Follow repository conventions unless they conflict with an approved requirement or safety rule.

## Phase 5 — Verification
Run relevant HTML/CSS/JS validation, unit/integration/browser tests where configured, accessibility checks, security review, performance measurements, and CI checks. Do not install new tooling without approval. Distinguish passed, failed, skipped, and not-run checks.

## Phase 6 — Review and delivery
Review the diff and acceptance criteria. Update bilingual local READMEs, root README, project context, and changelog as applicable. Use branches/commits/PRs only within approved scope. Report links/identifiers only when actually returned by tools.

## Phase 7 — Maintenance
Track open issues, technical debt, dependency/security updates, performance regressions, and documentation drift. Propose changes with impact analysis and approval gates.
