# Provenance

## Upstream

- **Repository:** <https://github.com/mattpocock/skills>
- **Commit:** `8497ce434abe59d36dc159ef47d46b4f84912c4f` (12 December 2026)
- **Licence:** MIT; each skill carries the upstream notice in its own `LICENSE`, so it travels with every installed copy
- **Additional attribution:** `pr` carries its own `CREDITS.md` and `metadata.credits`, unchanged from upstream

Review the upstream diff for every skill below before moving the pin.

## Skills

| Skill | Upstream path |
|---|---|
| `code-review` | `skills/engineering/code-review/` |
| `codebase-design` | `skills/engineering/codebase-design/` |
| `diagnosing-bugs` | `skills/engineering/diagnosing-bugs/` |
| `domain-modeling` | `skills/engineering/domain-modeling/` |
| `grill-with-docs` | `skills/engineering/grill-with-docs/` |
| `grilling` | `skills/productivity/grilling/` |
| `implement` | `skills/engineering/implement/` |
| `improve-codebase-architecture` | `skills/engineering/improve-codebase-architecture/` |
| `pr` | `skills/engineering/pr/` |
| `tdd` | `skills/engineering/tdd/` |
| `to-spec` | `skills/engineering/to-spec/` |
| `to-tickets` | `skills/engineering/to-tickets/` |
| `triage` | `skills/engineering/triage/` |

`diagnosing-bugs`, `domain-modeling`, `pr` and every `agents/openai.yaml` are unchanged from upstream.

`issue-tracker` is not from upstream. It is written for this package, and replaces upstream's `setup-matt-pocock-skills` and the per-repository files that skill writes.

## Edits from upstream

1. **Harness-neutral loading.** Skills are loaded by name, not through a harness's skill tool or a slash command. (`grill-with-docs`, `implement`, `improve-codebase-architecture`, `tdd`, `triage`)
2. **Sub-agent fallback.** When no sub-agent is available, the work is done directly; a skill that reports or presents its work says it ran without sub-agents. (`code-review`, including its description; `codebase-design`'s design-it-twice pattern; `grilling`; `improve-codebase-architecture`)
3. **Alignment records go in the issue.** Glossary terms and ADRs settled while grilling are kept in the body of an issue, or of the pull request being triaged, not in repository files. Opening an issue needs the user's say-so. `to-spec` copies them into the spec, a PR's agent brief asks for them, an ADR on an issue `triage` closes as `wontfix` moves to a follow-up issue, and `implement` writes those not yet in the repository with the change. (`grill-with-docs`, including its description; `implement`; `improve-codebase-architecture`; `to-spec`; `triage`)
4. **The tracker comes from `issue-tracker`.** Where upstream says the tracker and its labels "should have been provided", sends the user to `setup-matt-pocock-skills`, or refers to the tracker document that skill writes, the skill loads `issue-tracker` or names the project's issue tracker. Issues go to the project's issue tracker, not to a named provider or the repository's remote. Upstream's local-files tracker isn't one, so `to-tickets` drops its local-files branch and template, and falls back to its Parent section where the tracker has no sub-issues, as that document did. (`code-review`, `grill-with-docs`, `implement`, `to-spec`, `to-tickets`, including its description, `triage`)
5. **Rejections stay on the tracker.** A rejected enhancement is recorded in the comment that closes it, opening `Out of scope: <concept>` and listing earlier rejections of the concept, and is found again by searching closed `wontfix` issues and pull requests. A reconsidered rejection gets a comment saying so. Nothing is kept in repository files: `OUT-OF-SCOPE.md` is rewritten around the tracker, and the enhancement example in `AGENT-BRIEF.md`, a brief for building the repository files, is removed. (`triage`)
