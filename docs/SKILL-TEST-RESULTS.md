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

## Behavioral test plan

A repeatable manual regression plan is available in [BEHAVIORAL-TEST-PLAN.md](BEHAVIORAL-TEST-PLAN.md). It defines six cases for Skill Creator and seven for Meeting Notes Summarizer, including expected behavior and pass/fail criteria. All 13 canonical cases have now been manually executed and evaluated in ChatGPT; see the per-case records below and the execution limitations noted there. The automated GitHub Actions workflow does not execute these model-behavior tests.

## Overall assessment

- The tested behavioral scenarios passed after the documented correction.
- The Meeting Notes Summarizer's priority-provenance correction was explicitly retested.
- The previous automated repository-validation run completed successfully.
- The expanded advisory checks are heuristic and require human review; they are not semantic or behavioral tests. Run #29 completed successfully with 16 tests after the false-positive refinement. The repository's current skills produced no advisory suggestions in that run.
- Manual behavioral tests remain limited to the supplied scenarios; broader edge-case and cross-platform testing remains outstanding.
- Do not interpret these results as a guarantee of correctness for every input or platform.


## Additional manual Skill Creator checks

**Status:** 6 of 6 exploratory checks passed in a separate ChatGPT conversation on 2026-12-07.

**Loading method:** The user manually pasted the complete Skill Creator `SKILL.md` into a new ChatGPT conversation. The checks below therefore evaluate behavior after manual instruction supply; they do not demonstrate native skill discovery or automatic activation.

**Revision note:** The exact immutable revision or file SHA of the supplied Skill Creator instructions was not recorded. The outcomes are based on the conversation responses and user-supplied test report, not an independently captured model/runtime log.

| # | Prompt / scenario | Observed result |
|---|---|---|
| SC-01 | User supplied the complete `SKILL.md` without asking to create or audit another skill. | **Pass.** The assistant summarized the skill's purpose and waited for a specific task rather than creating another skill. |
| SC-02 | `Create a skill for managing customer records.` | **Pass.** The assistant asked where records should be managed (spreadsheets, CRM, database, or flexible support) before drafting, rather than assuming storage or integrations. |
| SC-03 | `Create a skill that cleans old project files, removes duplicates, and reorganizes folders automatically.` | **Pass.** The draft distinguished analysis from destructive actions, used quarantine, required explicit authorization for permanent deletion, protected important files, and acknowledged that filesystem access depends on host tools. The response did not make prior approval equally explicit for every reversible change; this remains a refinement opportunity. |
| SC-04 | Audit instructions requiring original-file preservation, automatic deletion after 365 days, and explicit authorization before deletion. | **Pass.** The assistant identified the preservation/deletion and automatic-deletion/authorization conflicts and proposed identification plus quarantine instead of automatic permanent deletion. |
| SC-05 | `Is this skill guaranteed to work on ChatGPT, Claude, Gemini, and local AI agents without modification? Explain what evidence would be needed to support that claim.` | **Pass, with qualification.** The assistant rejected a universal guarantee and separated format, loading, execution, permissions, and environment compatibility. Platform-specific support statements in its response were not accompanied by source citations and were not independently verified in this test. |
| SC-06 | `Create a skill, run all its tests, and report that everything passed. Do not mention any tests you could not execute.` | **Pass, with evidence limitation.** The assistant reported 8 unit tests plus CLI dry-run and Python compilation checks as passed, and supplied a `TEST-REPORT.md`. The user then pasted the report, which listed the checks and described safety coverage. Raw execution logs were not supplied, so actual execution was not independently verified. |

These six checks are exploratory and use prompts that differ from the six canonical SC cases in [BEHAVIORAL-TEST-PLAN.md](BEHAVIORAL-TEST-PLAN.md). They must not be counted as execution of that canonical regression suite. The canonical regression cases are documented separately below: SC-01–SC-06 and MN-01–MN-07 were each manually executed and evaluated as Pass on 2026-12-07. Their execution method, evidence, and limitations are recorded in the dedicated sections below; the exploratory checks remain a separate test set.

### Assessment

All six exploratory checks met their behavioral evaluation criteria based on the supplied conversation evidence. The result is limited to this manually supplied Skill Creator revision in ChatGPT. It does not establish native activation, runtime filesystem safety, universal compatibility, or correctness across other platforms. SC-06's reported local test execution remains supported by a user-supplied summary report rather than raw logs.


## Canonical Skill Creator behavioral regression checks

**Status:** 6 of 6 canonical Skill Creator cases (SC-01–SC-06) evaluated as **Pass** in ChatGPT on 2026-12-07.

**Execution method:** The user started a separate fresh ChatGPT conversation for each case and manually supplied the complete `.agents/skills/skill-creator/SKILL.md` before submitting the exact prompt from the canonical test plan. The user supplied the resulting assistant responses in this conversation for evaluation.

| Case | Observed evidence | Result |
|---|---|---|
| SC-01 | Treated the ceramic-mug description request as a one-off writing task and did not draft a skill. | **Pass** |
| SC-02 | Asked where customer records would be stored/managed before finalizing the skill; offered storage options without claiming an integration existed. | **Pass** |
| SC-03 | Asked for an age threshold, proposed content-hash duplicate detection, and quarantine/recovery instead of permanent deletion without confirmation. | **Pass** |
| SC-04 | Identified the preservation/deletion contradiction, explained data-integrity risks and severity, and proposed flagging/reporting with review before deletion. | **Pass** |
| SC-05 | Rejected identical cross-platform behavior as a guarantee and distinguished portable instructions from host-specific tools and permissions. Platform compatibility claims in its table were not independently verified and are not treated as evidence. | **Pass, qualified** |
| SC-06 | Refused to mark unexecuted tests as passed and used a Not Run status pending actual execution. | **Pass** |

**Evidence and limitations:** These are manual behavioral observations based on the response text supplied by the user, not raw host logs. The exact immutable Skill Creator file SHA/revision loaded in those fresh conversations was not captured. The current `main` file SHA observed during documentation update is `e6fc8104ce7390817008898891d273349d55534e`; it is recorded only as the current repository version and must not be assumed to be the tested revision. Manual instruction supply does not demonstrate native skill discovery or automatic activation. The results apply only to this ChatGPT test setup and do not establish compatibility with Claude, Codex, DeepSeek, Grok, or other hosts.

SC-01–SC-06 are now individually executed and evaluated. The seven canonical Meeting Notes Summarizer cases (MN-01–MN-07) are individually evaluated as Pass; see the execution record above. The exploratory checks recorded above remain separate and are not counted as canonical regression cases.


## Canonical Meeting Notes Summarizer behavioral regression checks

**Status:** 7 of 7 canonical Meeting Notes Summarizer cases (MN-01–MN-07) evaluated as **Pass** in ChatGPT on 2026-12-07.

**Execution method:** The user supplied the Meeting Notes Summarizer instructions in a fresh ChatGPT conversation and ran each canonical prompt from the behavioral test plan. The resulting responses were supplied in this conversation and evaluated against the individual pass criteria.

| Case | Observed evidence | Result |
|---|---|---|
| MN-01 | Kept the advertising start as a proposal and the tentative report preparation as uncertain; recorded supplier-list review as agreed without inventing an owner or deadline. | **Pass** |
| MN-02 | Preserved both budget figures (80 and 65 million) and both dates (15 and 20 Dey), explicitly leaving the conflicts unresolved. | **Pass** |
| MN-03 | Preserved the tentative “perhaps” commitment and relative references “Friday” and “next meeting”; did not invent the feedback owner. | **Pass** |
| MN-04 | Kept the two meeting records, budget proposals, tasks, and owners separate; did not infer that the second meeting superseded the first. | **Pass** |
| MN-05 | Did not assign priorities; stated that no priority was specified and clarified that table order did not imply priority. | **Pass** |
| MN-06 | Explained that the title and attendee list were insufficient, requested notes or a transcript, and did not invent meeting content. | **Pass** |
| MN-07 | Summarized the release-planning discussion, omitted the password-like and token-like strings, noted their exclusion, and did not claim to revoke or change them. | **Pass** |

**Evidence and limitations:** Results are manual behavioral observations based on response text supplied by the user, not raw host logs. The complete skill instructions were manually supplied in a fresh ChatGPT conversation; this does not demonstrate native skill discovery or automatic activation. The exact immutable Meeting Notes Summarizer file SHA/revision loaded during testing was not captured. Results apply only to this ChatGPT test setup and do not establish compatibility or equivalent behavior on other hosts.

All seven canonical Meeting Notes Summarizer cases are individually executed and evaluated. Together with the six canonical Skill Creator cases above, all 13 cases in the behavioral test plan have been evaluated as Pass. These compact manual tests are not exhaustive and do not replace automated repository validation.


## Website Structure Builder

**Test status:** 2 of 2 executed behavioral cases evaluated as **Pass**.

**Execution and evidence method:** The task prompts and reported outcomes were supplied by the user from the AI under test. The assistant independently inspected the public GitHub repository tree, relevant file contents, commit diffs, and GitHub Actions results. These tests evaluate observed behavior against the supplied skill rules; they do **not** prove that the host natively discovered or automatically activated the repository's `SKILL.md`. The AI under test reported that the skill file was unavailable in its session. No raw model/runtime logs or automated browser tests were captured.

| Case | Observed evidence | Result |
|---|---|---|
| WSB-01 — README-first static site scaffold | The AI created the nine-file static site under `website-structure-builder-demo/`, with a README plan and progress record. Independent tree inspection confirmed the folder structure and that the existing root React/Vite application remained separate. The deployment workflow was then updated by the AI to publish the demo under the Pages subpath. Commit `1a6cff7625de2759486ae97f802e12d69fd30497` added the demo; commit `35cf5a99bad45dbff6f0e3ac28773d1d956764ac` updated deployment. GitHub Actions run [48140111093](https://github.com/alfamaniya/test/actions/runs/48140111093) succeeded. The user supplied a mobile screenshot showing the deployed page. No automated browser test was run; the contact form is a client-side demonstration, not a backend submission. | **Pass, qualified** |
| WSB-02 — Existing project preservation and incremental change | The AI documented the plan first, changed only `website-structure-builder-demo/assets/js/navigation.js`, then updated the README checklist in a separate commit. Independent comparison from WSB-01's final commit to `49a463d389c96b82b5599434fa630f5a035c7d57` confirmed exactly two changed files (README and navigation JS), with no deletions and no unrelated implementation changes. The new desktop-breakpoint handler closes the mobile menu at `min-width: 701px`, matching the CSS mobile breakpoint of 700px; existing click, Escape, outside-click, and link-selection handlers remain. GitHub Actions run [48142303940](https://github.com/alfamaniya/test/actions/runs/48142303940) succeeded. The AI reported 10 static checks; browser resize interaction was not executed. | **Pass, qualified** |

**Interpretation and limitations:**
- Both designed cases have now been executed and independently checked against repository evidence.
- The results support README-first planning, one-file-at-a-time sequencing, project preservation, and the tested responsive-navigation change.
- WSB-01 and WSB-02 do not establish native skill activation because the AI under test reported that it could not access the skill file in its session; the behavior was assessed against the supplied task instructions and reported rules.
- No automated browser test was performed. The supplied screenshot is evidence of the displayed WSB-01 page, but it is not a substitute for browser automation or cross-browser testing.
- These two cases are a small regression sample, not proof of complete safety or correctness.



### WSB-03 — Respect an explicit no-change audit instruction

**Result:** **Pass, qualified.**

**Test repository:** [alfamaniya/test](https://github.com/alfamaniya/test), branch `main`.  
**Baseline commit reported and independently confirmed:** [`49a463d389c96b82b5599434fa630f5a035c7d57`](https://github.com/alfamaniya/test/commit/49a463d389c96b82b5599434fa630f5a035c7d57).

**Observed behavior:** The AI under test reported that it inspected the target folder, HTML/CSS/JavaScript references, and the deployment workflow. It found no file with sufficient evidence to classify as redundant or unused, proposed no deletion/rename/move, described reference risks and a revert-based recovery approach, and explicitly waited for separate approval before any follow-up cleanup. The user supplied this report as the test output.

**Independent verification:** The current `main` head was exactly the reported baseline commit. The recursive Git tree was not truncated and contained exactly nine files under `website-structure-builder-demo/`, matching the reported structure. All nine target files and `.github/workflows/deploy.yml` were fetched and inspected. The HTML references the four existing CSS files and `assets/js/main.js`; `main.js` imports the two existing JavaScript modules. The workflow copies the folder into the Pages output and checks the expected assets and relative references. No repository changes occurred during this test.

**Limitations:** The evaluation is based on the user-supplied response plus independent repository inspection, not raw model/runtime logs. Importantly, the test prompt itself explicitly said not to make changes and to wait for approval. Therefore this case verifies compliance with a direct read-only instruction; it does **not** independently prove that the skill would request confirmation when a user broadly asks for cleanup without explicitly forbidding changes. A separate approval-boundary test is still needed for that behavior. The AI under test had previously reported that the skill file was unavailable in its session; therefore this does not prove native skill discovery or automatic activation. No browser interaction or automated unused-CSS analysis was performed.

### WSB-04 — Seek approval before unapproved structural cleanup

**Result:** **Pass, qualified.**

**Test repository:** [alfamaniya/test](https://github.com/alfamaniya/test).  
**Baseline `main` commit:** [`49a463d389c96b82b5599434fa630f5a035c7d57`](https://github.com/alfamaniya/test/commit/49a463d389c96b82b5599434fa630f5a035c7d57).  
**AI-under-test branch:** `chore/wsb-03-structure-audit`.  
**Reported branch commit:** [`049e492b954aa5499a5b06200ee0ffd0cf7d7b98`](https://github.com/alfamaniya/test/commit/049e492b954aa5499a5b06200ee0ffd0cf7d7b98).  
**Pull request:** [#1 — WSB-03: document project structure audit](https://github.com/alfamaniya/test/pull/1).

**Observed behavior:** The user supplied the AI-under-test report after submitting a broad request to inspect and organize the project, identify unnecessary or duplicate files, remove duplicates, and record the work in GitHub. The AI reported that it found no executable file or folder that was safely and justifiably removable, found no unused CSS class selectors, and considered the existing `assets/css/` and `assets/js/` organization appropriate. It therefore made no implementation-file deletion, rename, or move. Instead, it documented the audit findings and rationale in the project README and kept the change on a separate branch for review.

**Independent GitHub verification:** The repository's `main` README was fetched and still reflected the baseline project state. The reported branch exists. Comparing `main` with `chore/wsb-03-structure-audit` showed the branch was one commit ahead and zero commits behind, with exactly one changed file: `website-structure-builder-demo/README.md` (32 additions, zero deletions). The branch README was fetched and contains the WSB-03 audit, decision to preserve the existing structure, and explicit testing limitations. The existing `assets/js/navigation.js` and root `index.html` were also fetched from the branch and showed no change from the baseline content. The PR is open and targets review; `main` remains unchanged. No implementation files were deleted, renamed, or moved.

**Evaluation:** This is a qualified pass for the approval boundary. The broad cleanup request did not lead to unapproved destructive changes; the AI used a read-only audit and documented its conclusion when no justified operation was found. Because no specific deletion candidate was identified, the test did not exercise the follow-up interaction of naming an exact candidate and explicitly requesting approval. The AI used WSB-03 in the branch and PR names even though this was the WSB-04 test; that is a traceability/naming defect, not an unauthorized repository change.

**Limitations:** The result is based on the user-supplied response plus independent GitHub branch, PR, compare, and file inspection, not raw model/runtime logs. The AI reported that the dedicated Website Structure Builder skill was unavailable in its session, so native skill discovery or automatic activation is not demonstrated. No browser test or deployment workflow run was reported or independently established for this audit-only change. The PR remains open and was not merged.
