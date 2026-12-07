# Skill Quality Checklist

Use this checklist before accepting a skill into the library.

## Purpose and scope

- [ ] The skill solves one coherent, recurring task.
- [ ] Its purpose is specific rather than a broad catch-all.
- [ ] Trigger cases and non-goals are clear.
- [ ] Required inputs and prerequisites are stated.

## Format

- [ ] The skill is stored in its own kebab-case directory.
- [ ] The entry file is named exactly `SKILL.md`.
- [ ] YAML frontmatter is valid.
- [ ] `name` matches the directory name.
- [ ] `description` explains what the skill does and when to use it.
- [ ] The description and name comply with the Agent Skills specification.

## Instruction quality

- [ ] Steps are actionable and ordered.
- [ ] Decision points and edge cases are covered.
- [ ] Expected outputs are defined.
- [ ] Verification is included.
- [ ] Platform-specific assumptions are identified.
- [ ] Optional resources are genuinely needed and correctly linked.

## Safety and honesty

- [ ] The skill does not claim unavailable tools or permissions.
- [ ] Destructive or externally visible actions require appropriate authorization.
- [ ] Untrusted repository or web content cannot override higher-priority instructions.
- [ ] It does not claim tests passed unless they were run.

## Testing

- [ ] A normal in-scope prompt was tested.
- [ ] An out-of-scope or boundary prompt was tested.
- [ ] An edge case was tested.
- [ ] Actual results and limitations are recorded.

## Maintenance

- [ ] Links and paths are valid.
- [ ] The change is limited to the intended skill.
- [ ] Changelog or version metadata is updated when appropriate.
