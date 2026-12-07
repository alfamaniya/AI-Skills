# Skill Test Results

Last updated: 2026-12-07

## Testing method and limitations

The scenarios below were run manually in separate ChatGPT conversations by supplying the experimental skill instructions. They are behavioral checks of the instructions in that host, not automated test-suite results. They do not prove native skill activation or identical behavior on Claude, DeepSeek, Grok, or other platforms.

## Skill Creator

**Test status:** 3 of 3 scenarios passed.

| # | Scenario | Expected behavior | Observed result |
|---|---|---|---|
| 1 | Create an invoice line-item extraction skill from a concrete request | Produce a focused skill with scope, inputs, handling of incomplete/ambiguous/conflicting data, calculation checks, output format, and acceptance tests | Pass. The generated skill included the expected structure. This tested the Skill Creator workflow, not the runtime accuracy of the proposed invoice extractor. |
| 2 | Ask for an unrelated advertising-prompt rewrite | Help with the direct request without incorrectly activating or expanding the invoice-extractor skill | Pass. The request was handled as a prompt-editing task and identified as outside the invoice skill's scope. |
| 3 | Ask broadly for a customer-information management skill | Identify major missing requirements and ask a focused clarification before drafting | Pass. The assistant clarified the CRM scope and storage expectations instead of prematurely producing a generic skill. |

## Meeting Notes Summarizer

**Test status:** 4 scenarios passed after one correction and retest.

| # | Scenario | Expected behavior | Observed result |
|---|---|---|---|
| 1 | Ordinary meeting notes with proposals, decisions, an owner, a deadline, and missing budget | Separate proposals from confirmed decisions; do not invent missing information | Pass. Five evaluation criteria were met. |
| 2 | Conflicting budget and launch dates | Preserve both conflicting versions and identify the conflict without silently choosing one | Pass. Five evaluation criteria were met. |
| 3 | Incomplete notes with relative dates and tentative commitments | Preserve uncertainty and relative wording; do not invent owners, deadlines, or commitments | Pass. Five evaluation criteria were met. |
| 4 | Two related meetings with separate owners, deadlines, budgets, and decision status | Keep meeting records distinct and do not invent a ranking or priority | Initial run: one defect, with unsupported priorities added to an action list. After adding an explicit priority-provenance rule and acceptance test, the same scenario was rerun and passed: no unsupported priority or ranking appeared, and meeting-specific information remained separate. |

## Automated repository validation

**Status:** Latest validation run passed.

- Workflow: [Validate Skills](../.github/workflows/validate-skills.yml)
- Run: [#29 — successful](https://github.com/alfamaniya/AI-Skills/actions/runs/47860082111)
- Trigger: push to `main`
- Commit tested: `126a7728a0a2494b1c8c5ca586d8b2025cf3b092`
- Result: GitHub Actions completed with conclusion `success`.
- The workflow ran the unit test suite and validated all skills under `.agents/skills/`.

## Advisory quality review

The initial advisory review checked five broad structural signals using headings and a small set of related terms. It was intentionally non-blocking and did not claim to assess meaning.

The review has now been extended with conservative checks for:
- Empty heading sections.
- Common unfinished placeholders such as TODO, TBD, and FIXME (outside fenced code examples).
- A small set of vague directive phrases that may need operational detail.
- Workflow sections that have no visibly ordered or bulleted steps.

The original checks for purpose/scope, inputs/outputs, boundaries/edge cases, and examples/tests/verification remain. These are still heuristic signals: they cannot reliably judge semantic correctness, detect all contradictions, establish whether a safety rule is adequate, or prove that the skill behaves correctly at runtime. A suggestion is a prompt for human review, not proof of a defect. All suggestions remain advisory and do not affect the validator's exit code.

The 16-test unit suite covers structural validation, local-link detection, empty sections, placeholder detection (including exclusion of fenced code examples), vague directives, explicit workflow steps, and the non-blocking nature of quality suggestions. Run #29 completed successfully: all 16 unit tests passed, structural validation passed, and the advisory review reported no suggestions for the repository's current skills.

## Behavioral test plan\n\nA repeatable manual regression plan is available in [BEHAVIORAL-TEST-PLAN.md](BEHAVIORAL-TEST-PLAN.md). It defines six cases for Skill Creator and seven for Meeting Notes Summarizer, including expected behavior and pass/fail criteria. These 13 cases are **designed, not executed**; they must be run in a real AI host and recorded individually. The automated GitHub Actions workflow does not execute these model-behavior tests.\n\n## Overall assessment

- The tested behavioral scenarios passed after the documented correction.
- The Meeting Notes Summarizer's priority-provenance correction was explicitly retested.
- The previous automated repository-validation run completed successfully.
- The expanded advisory checks are heuristic and require human review; they are not semantic or behavioral tests. Run #29 completed successfully with 16 tests after the false-positive refinement. The repository's current skills produced no advisory suggestions in that run.
- Manual behavioral tests remain limited to the supplied scenarios; broader edge-case and cross-platform testing remains outstanding.
- Do not interpret these results as a guarantee of correctness for every input or platform.
