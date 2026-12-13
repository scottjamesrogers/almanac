# Provenance

## Upstream

- **Repository:** <https://github.com/mattpocock/skills>
- **Commit:** `8497ce434abe59d36dc159ef47d46b4f84912c4f` (12 December 2026)
- **Licence:** MIT; each skill carries the upstream notice in its own `LICENSE`, so it travels with every installed copy

Review the upstream diff for every skill below before moving the pin.

## Skills

| Skill | Upstream path |
|---|---|
| `grill-with-docs` | `skills/engineering/grill-with-docs/` |
| `grilling` | `skills/productivity/grilling/` |
| `domain-modeling` | `skills/engineering/domain-modeling/` |

`domain-modeling` and every `agents/openai.yaml` are unchanged from upstream.

## Edits from upstream

1. **Harness-neutral loading.** Skills are loaded by name rather than through a harness's skill tool. (`grill-with-docs`)
2. **Sub-agent fallback.** Facts are looked up directly when no sub-agent is available. (`grilling`)
3. **Alignment records go in the issue.** Glossary terms and ADRs settled while grilling are kept in the body of an issue on the remote, not in repository files; they are written to the repository when the issue is implemented. Opening an issue needs the user's say-so. (`grill-with-docs`, including its description)
