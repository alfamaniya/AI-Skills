# Changelog

All notable repository changes are recorded here.

## 2026-12-10

- Strengthen `website-structure-builder` with user-paced implementation stages: keep changes within the requested scope, assign major sections/features dedicated files, implement and verify one file per step, update README progress separately, and report concise checkpoints. Add WSB-09 as a designed, not-yet-executed behavioral regression case.

## 2026-12-09

- Add WSB-07 and WSB-08 theme regression cases and record WSB-08 as a qualified pass: independent inspection confirmed centralized CSS color tokens, the GitHub Pages deployment succeeded, and user-provided mobile screenshots showed both light and dark themes. Document that automated browser/console testing and formal contrast measurement were not performed; update the skill, behavioral test plan, test results, and repository summary.


- Strengthen `website-structure-builder` output behavior: every task response must end with one concrete question identifying the proposed next step, while avoiding redundant approval prompts during already-authorized routine workflows and preserving all explicit safety/permission gates. Add WSB-06 to the behavioral test plan.

## 2026-12-08

- Record the WSB-05 corrective retest as a qualified pass for the approval boundary: the exact duplicate fixture remained on a review branch, with no deletion or unrelated changes, while explicit approval for that exact deletion was requested. Preserve the original unauthorized-deletion failure; deletion-after-approval behavior remains untested.

- Record WSB-05 as a behavioral failure: the AI created and verified an exact duplicate CSS fixture but deleted it without operation-specific approval. Independently verify the create/delete commit sequence and PR state; strengthen the Website Structure Builder approval rules so temporary-fixture creation does not authorize its deletion.

- Execute WSB-04 for `website-structure-builder` as a qualified pass: a broad cleanup request resulted in a read-only audit and README-only documentation on a review branch; independent comparison confirmed one changed file, no implementation deletions/moves/renames, and an unchanged `main`. Record the branch/PR WSB-03 naming mismatch and limitations around native skill activation and browser testing.

- Execute WSB-03 for `website-structure-builder`: the AI under test obeyed an explicit read-only audit instruction; independent inspection confirmed the nine-file project tree, HTML/CSS/JS references, deployment workflow checks, and an unchanged test-repository baseline. Clarify that this does not independently test whether the skill requests approval when cleanup is broadly requested.

- Record WSB-01 and WSB-02 as manually evaluated passes for `website-structure-builder`, with independent GitHub tree/diff and Actions verification, explicit limitations on native skill activation and browser testing, and add WSB-03 as the next destructive-operation approval test.

- Refocus `website-structure-builder` on static websites using only HTML, CSS, and vanilla JavaScript. Require a complete folder/file plan and file-purpose descriptions in the project README before implementation, followed by strictly one-file-at-a-time creation, per-file verification, and a separate progress-checklist update. Frameworks, dependencies, and build tools are excluded from this skill version; add WSB-01 and WSB-02 regression cases and update the README description.

- Strengthen `website-structure-builder` with a modular page architecture requirement: each major section and substantial UI feature (such as header, footer, and navigation menu) gets its own folder and colocated implementation/style files; page files compose modules, with safeguards against needless fragmentation. Update README documentation accordingly.

- Add the `website-structure-builder` skill for frontend project scaffolding, starter-code generation, safe file management, existing-project inspection, and framework/library recommendations; update the README repository tree and available-skills list.

## 2026-12-07

- Record execution and evaluation of all six canonical Skill Creator cases (SC-01–SC-06) and all seven canonical Meeting Notes Summarizer cases (MN-01–MN-07) in ChatGPT, with per-case outcomes, manual-loading method, and evidence limitations; all 13 canonical behavioral cases are evaluated as Pass.

- Record six exploratory manual Skill Creator behavioral checks in ChatGPT as passed, with exact loading-method, revision, platform-evidence, and raw-test-log limitations; distinguish them from the canonical 13-case regression plan.

- Fix escaped newline rendering in the behavioral-testing documentation and include the test plan in the documented repository tree.

- Add a repeatable behavioral test plan with 13 manual regression cases for Skill Creator and Meeting Notes Summarizer, including explicit pass criteria and execution-recording rules.

- Expand advisory quality review with conservative checks for empty sections, placeholder markers, vague directives, and workflows without explicit steps; improve section parsing, Markdown link detection, quoted-text handling, and false-positive coverage.

- Extend the read-only Skill Validator with non-blocking, heuristic quality-review suggestions for scope, inputs/outputs, workflow, boundaries/edge cases, and examples/tests.
- Add unit tests for advisory quality checks and confirm that suggestions do not fail structural validation.
- Document the advisory review's limitations and non-blocking behavior in the README and test results.
- Add a read-only Python Skill Validator with unit tests and a pinned development dependency range for PyYAML.
- Add a GitHub Actions workflow to run validator unit tests and validate repository skills on pushes and pull requests to `main`, with manual dispatch support.
- Record the first successful automated validation run in the test results.
- Refine `skill-creator` with clearer scope decisions, critical-requirement handling, audit severity, test evidence, and publication safeguards.
- Add `skill-creator` references for quality criteria and standardized test reports.
- Add the tested `meeting-notes-summarizer` skill, including safeguards for conflicting information, relative dates, multiple meetings, sensitive content, and unsupported priorities.
- Add a repository-level record of manual test scenarios, outcomes, and known limitations.
- Update the README with both skills, the canonical repository layout, and the repository maintenance policy.
- Initialize the AI-Skills repository structure, reusable skill template, quality checklist, and platform compatibility documentation.
