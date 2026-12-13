# Provenance

## Upstream

- **Repository:** <https://github.com/mattpocock/skills>
- **Commit:** `8497ce434abe59d36dc159ef47d46b4f84912c4f` (12 December 2026)
- **Licence:** MIT; each skill carries the upstream notice in its own `LICENSE`, so it travels with every installed copy

Review the upstream diff for every skill below before moving the pin.

## Skills

| Skill | Upstream path |
|---|---|
| `retro` | `skills/engineering/retro/` |
| `writing-for-agents` | `skills/productivity/writing-for-agents/` |

`writing-for-agents` and its `agents/openai.yaml` are unchanged from upstream.

## Edits from upstream

1. **Harness-neutral loading.** Skills are loaded by name, not through a harness's skill tool or a slash command. (`retro`)
2. **Any agent session.** A retrospective covers any agent session, not only a coding one. Code-only material stays, behind its _Use when_ conditions, except where it would misfire outside code: the missing-guardrail finding applies only to a code repository, steering instructions may move to a skill or a doc as well as to coding standards or automated checks, and implementation and review are what coding work often goes through, not all work. (`retro`, including its description and `agents/openai.yaml`)
3. **Installed files change at their source.** A candidate that changes a file installed from a package is proposed at the package's source, not in the installed copy. (`retro`)
