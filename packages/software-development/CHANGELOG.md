# Changelog

## 6.0.0

- `improve-codebase-architecture` presents its shortlist in chat as Markdown instead of creating and opening an HTML report. It no longer ships the HTML scaffold or requires diagrams. The chosen candidate still goes to `align` through an issue.
- The architecture scan uses `codebase-design`'s deletion test. Without a named focus, recent changes guide where the scan starts, not what it can consider.

## 5.3.0

- `code-review`'s Spec sub-agent distinguishes findings that must be fixed from judgement calls (points that are optional or a matter of taste), as its Standards sub-agent already does.
- `implement` reviews again only after fixing a material finding (one its reviewer doesn't call a judgement call) or a defect in agreed wording, even one its reviewer called a judgement call. Fixing judgement calls alone starts no new pass. It still fixes and commits every finding it agrees with, runs at most three passes on the whole diff in fresh sub-agents, and fixes what the third finds too.
- `implement` still lists in the pull request's body each declined finding with its reason, and now lists each fix made after the last pass, which no pass reviewed, in place of the findings left after the third pass. Corrections to agreed wording and possible defects are listed as before.
- The package's glossary defines **Material finding**.

## 5.2.0

- `domain-modeling` checks each record as it's drafted, and any agreed wording (the text an issue's brief gives word for word), against six labelled defect tests. Wording has a defect if it states something untrue of the repository; contradicts the glossary or another record; uses a domain term the glossary or repository doesn't define, or defines differently; breaks its record's format; doesn't parse, or can be read two ways; or breaks a convention the text around it follows. Length is a defect only where a format sets a count.
- `implement` fixes a review finding on agreed wording when it's a defect, comments on the issue with the old text, the new text and the test it fails, and lists it in the pull request's body under "Corrections to agreed wording". It declines any other finding on agreed wording, listing one it can't tell is a defect under "Possible defects" rather than with the declined findings. On a pull request, it reports a correction in the body, and in the reply to the review comment that raised it, if one did. It never edits the issue's body. Every pass, and any later run on the pull request, reviews against the brief together with the corrections already recorded. Its confirmation for an issue names the comment.
- `align`'s adversarial pass also checks each draft of the brief's agreed wording against those tests. The agent fixes each defect, lists it with its old text, new text and test in the approach comment, and doesn't count it as a departure that calls for sign-off: its "Who decides" makes such a fix the agent's to settle. A finding on a draft that isn't a defect is the user's to decide. The step that writes the brief checks its Decision and Acceptance the same way.
- The package's glossary defines **Agreed wording**, and the README's row for building an issue names the comment.

## 5.1.2

- The package has a README: what it's for and whether it fits a project, the user-invoked skills and when to start each, where its states are defined, and how to replace `issue-tracker` for another tracker. No skill changed.

## 5.1.1

- `domain-modeling`'s ADR template gives no sentence count, which was read as a cap. It asks for what was decided and why, short enough to read at a glance.

## 5.1.0

- `code-review`'s Standards and Spec sub-agents have no word cap on their reports, which dropped findings on large diffs.
- `domain-modeling` qualifies a generic noun with the concept that owns it (**Message Action**, not **Action**) when it would mean two things in one context.
- `implement` loads `tdd` before any change in behaviour, not only "where possible, at pre-agreed seams".
- `improve-codebase-architecture`'s HTML report renders Mermaid with its default, strict security level.
- The upstream pin moves to `a4351dd` (27 December 2026).

## 5.0.2

- The package's own decisions and vocabulary are recorded in its `docs/adr/` and `GLOSSARY.md`. No skill changed.

## 5.0.1

- `PROVENANCE.md` defines each kind of skill (adapted, composed or own) alongside what moving the pin involves for it, and says that `diagnosing-bugs` and `pr` are adapted with no edits.

## 5.0.0

- `implement` takes a ready issue or a pull request, in place of a spec or tickets. Given an issue whose linked pull request is open, it works on that pull request and never opens a second branch.
- `implement` asks one confirmation at the start, naming each action ("implement #n, push `<branch>`, open a PR", or "address N review comments and failing CI on #x, push to `<branch>`"), then runs without further prompts.
- `implement` builds an issue on a new branch linked to it, `<n>-<slug>` from the default branch: in place when the checkout is clean and on the default branch, otherwise in a worktree at `../<repo>-<n>`, which it says, and always in a worktree when the project's instructions or the user say so. It never stashes, commits or switches away from work that isn't its own.
- `implement` loads `diagnosing-bugs` for a Bug.
- `implement` reviews with both axes of `code-review` in fresh sub-agents, fixes and commits every finding it agrees with, and reviews again, until a pass finds nothing more to fix or after three passes.
- `implement` now pushes. For an issue, it opens a ready-for-review pull request with the `pr` body, closing the issue on merge and listing declined and leftover review findings with their reasons. For a pull request, it pushes to its branch and replies to each review comment with what changed or why not, leaving resolving threads to the user.
- Add `land`, user-invoked, which merges a pull request whose CI passed and that has no open review comment. It asks once, naming the pull request, the method and the full head SHA, merges at that SHA with the project's method or squash, deletes the local branch and any remote branch the host left, and confirms the issue closed.
- `issue-tracker` gives the query for a pull request's review threads and whether each is resolved, and defines its open review comments, which `implement` addresses and `land` checks for.

## 4.0.0

- Add `align`, user-invoked, which aligns one issue, a parent included, into a brief. In order: value, asked alone; the environment facts the design depends on; intent and scope with the user; a split into a parent and child slices where the issue holds more than one; an implementation approach, checked by an adversarial pass and put to the user for sign-off only when a fixed list of triggers applies; the issue's body rewritten in place as the brief (Problem, Decision, Acceptance, Out of scope, Domain notes); then its category and the ready label. A reach check runs whenever it records an ADR or project-instruction line that spans issues.
- `triage` reviews the backlog in place of moving one issue through triage roles. It reads cheaply first, reports the frontier, dependencies, overlap, scope, order, sizing, work in progress and proposed parents, and writes only links, closures and short comments after the user confirms. Given a single issue, it points to `align`. It no longer triages external pull requests, posts triage notes, or writes agent briefs.
- `issue-tracker` shows an issue's state through the tracker's own features: open with no ready label, `ready-for-agent`, native blocked-by links, linked branches and PRs, and close reasons. It drops the `needs-triage`, `needs-info`, `ready-for-human` and `wontfix` labels, and its section on pull requests.
- `issue-tracker` records each issue's category, Bug, Feature or Task, as the tracker's native issue type, or a label of the same name. `enhancement` goes.
- `issue-tracker` reads the tracker cheaply first, and holds the rules for closing a rejection: a few lines opening `Out of scope: <concept>`, earlier rejections found by close reason, and an offer of a negative ADR for a lasting reason.
- No tracker write carries an AI disclaimer.
- Remove `grill-with-docs`, `to-spec` and `to-tickets`, and `triage`'s `AGENT-BRIEF.md` and `OUT-OF-SCOPE.md`. Use `align` in their place.
- `improve-codebase-architecture` hands the chosen candidate to `align` through an issue, in place of grilling it.

## 3.1.0

- `grilling` lets a skill that loads it say which decisions are the agent's to settle and report, rather than put to the user. Without one, every decision is still the user's.
- `domain-modeling` offers an ADR for a decision not to do something when it's likely to be proposed again, in place of "hard to reverse". A negative ADR uses the ordinary template, titled as what isn't done.
- `domain-modeling`'s ADR template asks for what was decided and why, names no issues and doesn't recount the evidence, so the ADR stands on its own.
- `domain-modeling` records a line for the project's instructions as it records glossary terms and ADRs: while aligning, word for word under `### Project instructions` in the issue's Domain notes, with the file and section it goes into; while implementing, in that file. `implement` writes those recorded on the ticket or its spec with the change.

## 3.0.0

- Aligning writes nothing to the repository or its working copy, and records on the issue tracker. Reading, commands that leave the repository as it was, and files outside it are allowed; writing files in the working copy, creating branches and committing are implementation, which begins only when the user authorises it. `issue-tracker` states the boundary, and `grill-with-docs`, `triage`, `to-spec`, `to-tickets` and `improve-codebase-architecture` state it where they act.
- A proposal for tracker changes carries only tracker changes. A repository change found while aligning gets an issue of its own.
- When a decision needs evidence that only new code can produce, the agent proposes a spike and waits for the user's say-so. A spike answers one question within a time box, runs in a detached worktree at `../<repo>-spike-<issue>` unless the project's instructions name another place, posts its answer as a comment on the issue, and removes the worktree.
- `triage` checks out a pull request in a detached worktree at `../<repo>-pr-<issue>` and removes it afterwards. It no longer switches the user's checkout.
- `domain-modeling` records glossary terms and ADRs where the current phase writes: in the issue while aligning, in `GLOSSARY.md` and `docs/adr/` while implementing.

## 2.0.1

- Record whether each skill is adapted from upstream or almanac's own.

## 2.0.0

- Rename the package from `engineering` to `software-development`. Install it from `packages/software-development`; `engineering` 1.0.0 stays installable from its tag.
- Add `code-review`, `codebase-design`, `diagnosing-bugs`, `implement`, `improve-codebase-architecture`, `pr`, `tdd`, `to-spec`, `to-tickets` and `triage`, adapted from mattpocock/skills.
- Add `issue-tracker`: which issue tracker a project uses, its triage labels and whether pull requests are triaged, for any tracker. Skills that use the tracker load it in place of upstream's setup skill.
- `grill-with-docs` records in an issue on the project's issue tracker, not on the repository's remote.
- The new skills differ from upstream in these ways:
  - Skills load other skills by name, not through a harness's skill tool or a slash command.
  - Skills that use the issue tracker load `issue-tracker` in place of `setup-matt-pocock-skills`, and name the project's issue tracker, not a provider.
  - `code-review`, `codebase-design` and `improve-codebase-architecture` do the work themselves when the harness has no sub-agents, and say so.
  - `triage` and `improve-codebase-architecture` record glossary terms and ADRs in the issue, not in repository files; `to-spec` and `to-tickets` carry them into the spec or tickets, every agent brief asks for them, and `implement` writes them to the repository with the change. Entries on an item that won't be implemented, such as a rejected architecture candidate's ADR or an issue or PR `triage` closes as `wontfix`, go to a follow-up issue that carries only them. Architecture reviews and triage respect ADRs still in open issues as well as those in the repository.
  - `triage` records a rejected request in the comment that closes it and finds earlier ones on the issue tracker, not in repository files.
  - `to-tickets` publishes only to the project's issue tracker, not to local files.

## 1.0.0

- Add `grill-with-docs`, `grilling` and `domain-modeling`, adapted from mattpocock/skills.
- Each skill carries the upstream licence in its own folder.
