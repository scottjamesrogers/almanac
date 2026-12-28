# Provenance

## Upstream

- **Repository:** <https://github.com/mattpocock/skills>
- **Commit:** `a4351dd7ce7ab86cc94a183efb05abaccbae2470` (27 December 2026)
- **Release:** after upstream's `v1.3.2`, the latest release at the pin
- **Licence:** MIT; each skill carries the upstream notice in its own `LICENSE`, so it travels with every installed copy
- **Additional attribution:** `pr` carries its own `CREDITS.md` and `metadata.credits`, unchanged from upstream

Each skill below is one of three kinds (ADR 0005), and its kind says what moving the pin involves:

- **Adapted:** taken from one upstream skill and keeping its shape (its name, purpose and steps in order), with any edits listed under _Edits from upstream_. Review its upstream diff and reapply its edits.
- **Composed:** built in almanac's own shape from parts of one or more upstream skills, keeping their wording where it still fits, with its sources listed under _Composed skills_. Review the upstream diff of every source it lists, and carry over or decline each refinement to a part it took, noting each declined one in this file.
- **Own:** no upstream source, so nothing to review.

## Skills

| Skill | Kind | Upstream path |
|---|---|---|
| `align` | composed | `skills/engineering/grill-with-docs/`, `skills/engineering/triage/`, `skills/engineering/to-tickets/` |
| `code-review` | adapted | `skills/engineering/code-review/` |
| `codebase-design` | adapted | `skills/engineering/codebase-design/` |
| `diagnosing-bugs` | adapted | `skills/engineering/diagnosing-bugs/` |
| `domain-modeling` | adapted | `skills/engineering/domain-modeling/` |
| `grilling` | adapted | `skills/productivity/grilling/` |
| `implement` | adapted | `skills/engineering/implement/` |
| `improve-codebase-architecture` | adapted | `skills/engineering/improve-codebase-architecture/` |
| `issue-tracker` | own | — |
| `land` | own | — |
| `pr` | adapted | `skills/engineering/pr/` |
| `tdd` | adapted | `skills/engineering/tdd/` |
| `triage` | composed | `skills/engineering/triage/` |

`diagnosing-bugs` and `pr` are adapted with no edits. Every adapted skill's `agents/openai.yaml` is unchanged from upstream except those of `implement` and `improve-codebase-architecture`.

`issue-tracker` replaces upstream's `setup-matt-pocock-skills` and the per-repository files that skill writes. Its rules for closing a rejection are a trimmed `skills/engineering/triage/OUT-OF-SCOPE.md`, rewritten around the issue tracker; it stays own, so nothing is reviewed for it on a pin move.

`land` has no upstream source: it merges a reviewed pull request and cleans up after it, which upstream leaves to the user.

## Composed skills

### `align`

Aligns one issue into a brief, in almanac's own order: value, environment facts, intent and scope, split check, implementation approach, the brief, then category and the ready label. It takes:

- from `grill-with-docs/SKILL.md`: loading `grilling` and `domain-modeling` together, the statement of the aligning boundary, and using the issue the user names or asking before opening one;
- from `triage/SKILL.md`: reading the issue and parsing earlier notes, exploring with the glossary and ADRs, the redundancy and prior-rejection checks (now the value step), and reproducing a bug from the reporter's steps;
- from `triage/AGENT-BRIEF.md`: the brief's principles (durability over precision, behaviour over procedure, criteria that can each be tested, an explicit out-of-scope section) with the good-and-bad pair under behaviour over procedure, written into the issue body in place of a comment; its template and examples are dropped;
- from `to-tickets/SKILL.md`: the vertical-slice rules, blocking edges, expand–contract for wide refactors, the breakdown put to the user for approval, opening slices blockers first with native links, and the spike-snippet exception.

### `triage`

Reviews the backlog in place of upstream's per-issue state machine. It takes from `triage/SKILL.md` the aligning boundary, resolving a bare `#42`, reporting one line per item with counts, and respecting ADRs recorded in open issues. Upstream's roles, inbound triage of issues and external pull requests, `needs-info` template, disclaimer and per-issue flow are dropped; the per-issue flow is `align`'s.

## Edits from upstream

1. **Harness-neutral loading.** Skills are loaded by name, not through a harness's skill tool or a slash command. (`implement`, `improve-codebase-architecture`, `tdd`)
2. **Sub-agent fallback.** When no sub-agent is available, the work is done directly; a skill that reports or presents its work says it ran without sub-agents. (`code-review`, including its description; `codebase-design`'s design-it-twice pattern; `grilling`; `implement`'s review loop; `improve-codebase-architecture`)
3. **Alignment records go in the issue.** `domain-modeling` records each glossary term and ADR where the current phase writes: while aligning, in the body of an issue; while implementing, in `GLOSSARY.md` and `docs/adr/`. Each alignment skill names the issue that holds its records, in place of overriding `domain-modeling`. Opening an issue needs the user's say-so. `implement` writes those not yet in the repository with the change. `improve-codebase-architecture` respects ADRs still in open issues as well as those in the repository, and records a rejected candidate's ADR in the follow-up issue that carries only records, as `issue-tracker` describes it. (`domain-modeling`; `implement`; `improve-codebase-architecture`)
4. **The tracker comes from `issue-tracker`.** Where upstream says the tracker and its labels "should have been provided", sends the user to `setup-matt-pocock-skills`, or refers to the tracker document that skill writes, the skill loads `issue-tracker` or names the project's issue tracker. Issues go to the project's issue tracker, not to a named provider or the repository's remote. (`code-review`, `implement`)
5. **Alignment writes nothing to the repository.** While aligning, the agent writes nothing to the repository or its working copy, and records on the issue tracker; reading, commands that leave the repository as it was, and files outside it are allowed. A proposal for tracker changes carries only tracker changes, and a repository change gets an issue of its own. A fact that needs new code is a spike: one question, a time box and the user's say-so, run in a detached worktree beside the repository and removed once its answer is a comment on the issue. `issue-tracker`, which has no upstream, states all of this; each alignment skill states the boundary where it acts and points there, and one that dispatches sub-agents to find facts holds them to it. `improve-codebase-architecture` uses the issue tracker if there are records to keep, rather than directing the agent to record by default. `grilling` doesn't state the boundary, since it is used outside software work. (`improve-codebase-architecture`; and `issue-tracker`)
6. **A loading skill may settle decisions.** `grilling` puts every decision to the user unless a skill that loads it says which decisions are the agent's to settle and report instead. (`grilling`)
7. **Negative ADRs, and short ADRs that stand on their own.** For a decision not to do something, "hard to reverse" in the bar for an ADR reads as "likely to be proposed again"; such an ADR uses the ordinary template, titled as what isn't done. In place of upstream's `1-3 sentences`, the template's body states what was decided and why, short enough to read at a glance; it names no issues and doesn't recount the evidence. (`domain-modeling`, in "Offer ADRs sparingly" and its `ADR-FORMAT.md`)
8. **Project-instruction lines are recorded like glossary terms and ADRs.** While aligning, `domain-modeling` records a line for the project's instructions word for word under `### Project instructions` in the issue's Domain notes, with the file and section it goes into; while implementing, it's written there. `implement` writes those recorded on the issue with the change. (`domain-modeling`, `implement`)
9. **Architecture hands over to `align`.** Once the user picks a candidate, `improve-codebase-architecture` opens or names an issue for it, with the candidate's shortlist entry as context instead of the report card, and tells the user to run `align` on that issue rather than running the upstream grilling loop. Its offer of an ADR for a rejected candidate stays. (`improve-codebase-architecture`, including its description and `agents/openai.yaml`)
10. **`implement` runs from a linked branch to a pull request.** It takes a ready issue or a pull request, not "a spec or tickets", and treats an issue whose linked pull request is open as that pull request. It starts with one confirmation naming each action, then a branch linked to the issue, in place or in a worktree by what's visible. It loads `diagnosing-bugs` for a Bug. It ends with a review loop of `code-review` in fresh sub-agents. It reviews again only after fixing a material finding (one its reviewer doesn't call a judgement call) or a defect in agreed wording, for at most three passes, fixes what the third finds too, and lists each fix made after the last pass. Then it pushes and opens a ready-for-review pull request with the `pr` body; for a pull request, it pushes to its branch and replies to each review comment. Its middle, from loading `tdd` to the full test suite, keeps upstream's wording; its commit goes to "the branch", not "the current branch". (`implement`, including its description and `agents/openai.yaml`)
11. **Agreed wording is checked for defects.** `domain-modeling` checks each record as it's drafted, and any agreed wording, against six defect tests, with length a defect only where a format sets a count. `implement`'s review loop loads it and sorts each finding on agreed wording by those tests. It fixes a defect, records the old and new text and the test in a comment on the issue, or on a pull request in its body and the reply to the review comment that raised it, and lists it in the pull request's body, but never edits the issue's body. It declines any other finding on agreed wording, noting one it can't tell is a defect as a possible defect. Every pass, and any later run on the pull request, reviews against the brief together with the corrections already recorded. Its confirmation for an issue names the comment. (`domain-modeling`, `implement`)
12. **Spec findings are labelled.** `code-review`'s Spec sub-agent brief also asks the reviewer to distinguish findings that must be fixed from judgement calls, points that are optional or a matter of taste, as its Standards brief does. The Standards brief, the aggregate step, the description and `agents/openai.yaml` are unchanged. (`code-review`)
13. **Architecture scan guidance.** Use `git log --oneline --name-only` to find the paths that guide where an unfocused scan starts, without excluding quieter areas. For suspected shallow modules, use the deletion test verbatim from `codebase-design` instead of the upstream concentration test. (`improve-codebase-architecture`)
14. **Architecture shortlist stays in chat.** Replace the HTML report with a Markdown shortlist in chat, without a report file, browser launch, report-specific renderer or CDN assets. Remove `HTML-REPORT.md` and drop the diagram requirement. Keep the candidate evidence and recommendation labels, with benefits in terms of locality, leverage or testing, and leave interface design to `align`. Flag conflicts with proposed ADRs as well as existing ones and explain why the friction warrants revisiting the decision. Give a top recommendation and ask the user to pick a candidate only when there are candidates; otherwise say the shortlist is empty. (`improve-codebase-architecture`, including its description)
