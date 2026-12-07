# Platform Compatibility

## Core portability

The repository uses the open Agent Skills structure: a directory containing a `SKILL.md` file with YAML frontmatter (`name` and `description`) and Markdown instructions. Optional scripts and reference files are platform- and environment-dependent.

A portable file format does not guarantee that every AI product can automatically discover, activate, or execute a skill.

## Usage approaches

### Native Agent Skills support

When the host product supports the Agent Skills format:

1. Put the skill in a directory recognized by that product.
2. Follow the product's installation and discovery rules.
3. Check whether the host supports optional scripts, references, and metadata.
4. Test activation and tool behavior in that host.

### Manual chat usage

When native skill loading is unavailable:

1. Open the skill's `SKILL.md`.
2. Copy its instructions into the conversation or attach the file if the product supports file uploads.
3. Tell the AI to follow the supplied instructions for the current task.
4. Provide any required project files and context separately.
5. Do not assume the AI can access the GitHub repository unless a GitHub integration or other access method is connected.

## Platform notes

### ChatGPT

Skill availability depends on the ChatGPT product surface, account eligibility, and how the skill is distributed. Standalone skill files can be used manually as conversation instructions where native loading is unavailable. Do not assume that every Free account or mobile app can install a repository skill directly.

### Codex

Codex supports repository-scoped skills in the `.agents/skills/` directory. A skill can be explicitly invoked or selected when its description matches a task. Tool access still depends on the Codex environment and its permissions.

### Claude

Claude product surfaces and Claude Code can have different skill-loading and file-access capabilities. Follow the documentation for the specific Claude surface being used. Manual use of the Markdown instructions is a fallback, not proof of native installation.

### DeepSeek and Grok

Do not assume native Agent Skills discovery. If the specific product surface does not document compatible skill loading, provide the `SKILL.md` instructions manually and verify the behavior with test prompts.

## GitHub access is separate

A skill does not create or grant GitHub permissions. Repository operations require an authenticated integration, a suitable coding environment, or a user-mediated workflow. Never place access tokens, passwords, or other secrets in a skill file or repository.

## Verification policy

Compatibility claims must be tested against the actual product surface and account in use. Record the product, surface, date, test prompt, observed behavior, and limitations before marking a platform as verified.
