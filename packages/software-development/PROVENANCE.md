# Provenance

## Upstream

- **Repository:** <https://github.com/mattpocock/skills>
- **Commit:** `8497ce434abe59d36dc159ef47d46b4f84912c4f` (12 December 2026)
- **Licence:** MIT; each skill carries the upstream notice in its own `LICENSE`, so it travels with every installed copy
- **Additional attribution:** `pr` carries its own `CREDITS.md` and `metadata.credits`, unchanged from upstream

Before moving the pin, treat each skill below by its kind (ADR 0005):

- **Adapted:** review its upstream diff and reapply its edits.
- **Composed:** review the upstream diff of every source it lists, and carry over or decline each refinement to a part it took, noting each declined one in this file.
- **Own:** nothing to review; it has no upstream source.

## Skills

| Skill | Kind | Upstream path |
|---|---|---|
| `code-review` | adapted | `skills/engineering/code-review/` |
| `codebase-design` | adapted | `skills/engineering/codebase-design/` |
| `diagnosing-bugs` | adapted | `skills/engineering/diagnosing-bugs/` |
| `domain-modeling` | adapted | `skills/engineering/domain-modeling/` |
| `grill-with-docs` | adapted | `skills/engineering/grill-with-docs/` |
| `grilling` | adapted | `skills/productivity/grilling/` |
| `implement` | adapted | `skills/engineering/implement/` |
| `improve-codebase-architecture` | adapted | `skills/engineering/improve-codebase-architecture/` |
| `issue-tracker` | own | — |
| `pr` | adapted | `skills/engineering/pr/` |
| `tdd` | adapted | `skills/engineering/tdd/` |
| `to-spec` | adapted | `skills/engineering/to-spec/` |
| `to-tickets` | adapted | `skills/engineering/to-tickets/` |
| `triage` | adapted | `skills/engineering/triage/` |

`diagnosing-bugs`, `pr` and every `agents/openai.yaml` are unchanged from upstream.

`issue-tracker` replaces upstream's `setup-matt-pocock-skills` and the per-repository files that skill writes.

## Edits from upstream

1. **Harness-neutral loading.** Skills are loaded by name, not through a harness's skill tool or a slash command. (`grill-with-docs`, `implement`, `improve-codebase-architecture`, `tdd`, `triage`)
2. **Sub-agent fallback.** When no sub-agent is available, the work is done directly; a skill that reports or presents its work says it ran without sub-agents. (`code-review`, including its description; `codebase-design`'s design-it-twice pattern; `grilling`; `improve-codebase-architecture`)
3. **Alignment records go in the issue.** `domain-modeling` records each glossary term and ADR where the current phase writes: while aligning, in the body of an issue, or of the pull request being triaged; while implementing, in `GLOSSARY.md` and `docs/adr/`. Each alignment skill names the issue that holds its records, in place of overriding `domain-modeling`. Opening an issue needs the user's say-so. `to-spec` and `to-tickets` copy them into the spec or tickets; every agent brief and `ready-for-human` write-up asks for them, and for a PR they go into its diff before it merges; and `implement` writes those not yet in the repository with the change. `improve-codebase-architecture` and `triage` respect ADRs still in open issues as well as those in the repository. Entries on an item that won't be implemented go to a follow-up issue that carries only them, labelled `ready-for-agent` with a brief and no category: `triage` moves those the user confirms still hold when it closes an issue or PR as `wontfix`, and `improve-codebase-architecture` records a rejected candidate's ADR there from the start. (`domain-modeling`; `grill-with-docs`, including its description; `implement`; `improve-codebase-architecture`; `to-spec`; `to-tickets`; `triage`)
4. **The tracker comes from `issue-tracker`.** Where upstream says the tracker and its labels "should have been provided", sends the user to `setup-matt-pocock-skills`, or refers to the tracker document that skill writes, the skill loads `issue-tracker` or names the project's issue tracker. Issues go to the project's issue tracker, not to a named provider or the repository's remote. Upstream's local-files tracker isn't one, so `to-tickets` drops its local-files branch and template, and where the tracker has no sub-issues, fills the template's Parent section in place of that document's `Part of #<parent>` line. (`code-review`, `grill-with-docs`, `implement`, `to-spec`, `to-tickets`, including its description, `triage`)
5. **Rejections stay on the tracker.** A rejected enhancement is recorded in the comment that closes it, opening `Out of scope: <concept>` and listing earlier rejections of the concept, and is found again by searching closed `wontfix` issues and pull requests. A reconsidered rejection gets a comment saying so. Nothing is kept in repository files: `OUT-OF-SCOPE.md` is rewritten around the tracker. (`triage`)
6. **Alignment writes nothing to the repository.** While aligning, the agent writes nothing to the repository or its working copy, and records on the issue tracker; reading, commands that leave the repository as it was, and files outside it are allowed. A proposal for tracker changes carries only tracker changes, and a repository change gets an issue of its own. A fact that needs new code is a spike: one question, a time box and the user's say-so, run in a detached worktree beside the repository and removed once its answer is a comment on the issue. `issue-tracker`, which has no upstream, states all of this; each alignment skill states the boundary where it acts and points there, and one that dispatches sub-agents to find facts holds them to it. `triage` checks out a PR in the same kind of worktree, so the user's checkout is never switched. `to-spec` and `to-tickets` take snippets from a spike where upstream says a prototype, and `to-tickets` makes a prefactor a ticket. `grilling` doesn't state it, since it is used outside software work. (`grill-with-docs`, `improve-codebase-architecture`, `to-spec`, `to-tickets`, `triage`; and `issue-tracker`)
7. **A loading skill may settle decisions.** `grilling` puts every decision to the user unless a skill that loads it says which decisions are the agent's to settle and report instead. (`grilling`)
8. **Negative ADRs, and ADRs that stand on their own.** For a decision not to do something, "hard to reverse" in the bar for an ADR reads as "likely to be proposed again"; such an ADR uses the ordinary template, titled as what isn't done. The template's body states what was decided and why, names no issues and doesn't recount the evidence. (`domain-modeling`, in "Offer ADRs sparingly" and its `ADR-FORMAT.md`)
9. **Project-instruction lines are recorded like glossary terms and ADRs.** While aligning, `domain-modeling` records a line for the project's instructions word for word under `### Project instructions` in the issue's Domain notes, with the file and section it goes into; while implementing, it's written there. `implement` writes those recorded on the ticket or its spec with the change. (`domain-modeling`, `implement`)
