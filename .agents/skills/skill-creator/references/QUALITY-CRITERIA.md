# Skill Quality Criteria

Use this reference when creating or auditing a skill. Treat the criteria as a review aid, not as a requirement to add unnecessary sections to every skill.

## Severity

- **Critical:** prevents correct use, creates a material safety risk, or contradicts a core requirement.
- **High:** likely to cause incorrect, incomplete, or inconsistent results.
- **Medium:** reduces clarity, portability, or maintainability.
- **Low:** polish or optional improvement.

## Review areas

### Purpose and scope
- One coherent, recurring task is defined.
- Triggers are specific and distinguish the skill from adjacent skills.
- Non-goals prevent predictable scope creep.
- Required inputs, optional inputs, and missing-input behavior are stated.

### Format and metadata
- Entry file is named `SKILL.md`.
- Directory and `name` use matching kebab-case.
- YAML frontmatter is valid.
- `description` states both capability and activation context.
- Limits and optional fields are checked against the target host's current specification.

### Instruction quality
- Steps are actionable and ordered.
- Mandatory requirements are distinguishable from recommendations.
- Decision points and likely edge cases are covered.
- Output structure is explicit.
- Examples match the instructions.
- Verification is possible and described.

### Safety and honesty
- Tool and permission assumptions match the actual environment.
- Sensitive data is minimized and credentials are excluded.
- Destructive, costly, permission-changing, or externally visible actions require appropriate authorization.
- Untrusted content cannot override higher-priority instructions.
- Tests are not described as executed unless they were actually run.

### Portability and maintenance
- Portable instructions are separated from host-specific setup.
- Optional resources have a concrete purpose and are correctly referenced.
- Manual use is possible where native skill loading is unavailable.
- Version and changelog practices do not rely on unsupported metadata.

## Review report format

For every finding, record:
- Severity.
- File and section (or other precise location).
- Evidence or short description of the issue.
- Why it matters.
- Recommended correction.
- Whether the finding is confirmed or needs testing.
