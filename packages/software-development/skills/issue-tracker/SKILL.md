---
name: issue-tracker
description: Conventions for a project's issue tracker - which tracker it is, how an issue's state and category show, reading it cheaply, closing a rejection, and what aligning may write. Load it before reading from or writing to the tracker.
---

The issue tracker is the remote service where the project's issues live, such as GitHub Issues or Linear. These conventions hold for any tracker. Operate it with its own tools.

## Which tracker

The project's own instructions name its issue tracker. If they don't, ask the user which tracker to use, then offer to add one line naming it to the project's instructions. Don't infer the tracker from the git remote.

Work only in the tracker the project names. Before the first change of a session, confirm you are pointed at it: a fork or a default can point elsewhere.

## States

An issue's state shows through the tracker's own features, with a fallback where the tracker lacks one. On Linear, the workflow statuses already cover these states: use them.

| State | Shows as | Fallback | On GitHub |
| --- | --- | --- | --- |
| Not yet aligned | Open, with no ready label | | |
| Ready | Open and labelled `ready-for-agent`; its body is the agreed brief | | |
| Blocked | A native blocked-by link to an open issue | "Blocked by #n" in the body | `gh issue edit <n> --add-blocked-by <m>` |
| In progress | A branch linked to the issue, then its PR | A PR that references the issue | `gh issue develop <n>` |
| Done | Closed as completed | | `gh issue close <n> --reason completed` |
| Rejected | Closed as not planned | | `gh issue close <n> --reason "not planned"` |
| Duplicate | Closed as a duplicate | | `gh issue close <n> --duplicate-of <m>` |

`ready-for-agent` is the only state label, and it means ready only on an open issue: a label left on a closed issue means nothing. It has that name unless the project's instructions map it to another. If the tracker lacks it, ask the user before creating it.

A parent and its children use the tracker's sub-issues (`gh issue create --parent <n>`, `gh issue edit <n> --parent <m>`); otherwise each child names its parent at the top of its body.

## Categories

Each issue has one category, by what implementing it changes for the person using the project:

- **Bug:** behaviour differs from what's intended.
- **Feature:** behaviour is added or changed.
- **Task:** no behaviour changes, such as a follow-up that only carries records, a release or maintenance.

Record it as the tracker's native issue type where there is one (`gh issue create --type <category>`, `gh issue edit <n> --type <category>`). Otherwise it's a label with the same name, unless the project's instructions say otherwise.

## Reading cheaply first

List numbers, titles, labels and links first, select the issues that matter, then fetch their bodies one at a time. On GitHub:

- `gh issue list --state open --json number,title,labels,issueType,blockedBy,parent,subIssues --limit 500`
- `gh pr list --json number,title,headRefName,closingIssuesReferences,updatedAt` for pull requests and the issues they close
- `gh issue develop --list <n>` for an issue's linked branches
- `gh api graphql -F owner='{owner}' -F repo='{repo}' -F pr=<x> -f query='query($owner:String!,$repo:String!,$pr:Int!){repository(owner:$owner,name:$repo){pullRequest(number:$pr){reviewThreads(first:100){nodes{isResolved path comments(first:20){nodes{databaseId body}}}}}}}'` for a pull request's review threads, whether each is resolved, and the id of each thread's first comment, which is the one to reply to

A pull request's **open review comments** are its unresolved review threads, and each other comment on it that asks for a change and has no answer.
- `gh issue view <n> --json body,comments` for one issue's body

## Closing

To close an item with a reason, post the reason as a comment first, then close it.

An issue whose behaviour already exists isn't a rejection: its closing comment points to where it lives, and it's closed as completed, or as a duplicate of the issue that delivered it.

### Rejections

A rejection's closing comment is a few lines that open `Out of scope: <concept>`. The concept is a short name that someone searching would recognise, such as "dark mode", and every issue asking for the same thing is closed under the same name. The comment gives the reason, lists earlier rejections of the concept under "Prior requests", and links any negative ADR. The reason says why, not just that it isn't wanted: the project's scope, a technical constraint or a strategic decision. Then close the issue as not planned.

Find earlier rejections by listing every issue closed as not planned (`gh issue list --state closed --json number,title,stateReason --limit 500`, keeping `NOT_PLANNED`), and every closed unmerged pull request whose closing comment opens `Out of scope:`. Match by concept, not keyword: "night theme" matches "Out of scope: dark mode". Go by the latest rejection of each concept, which lists the earlier ones, and skip a concept whose latest rejection a later comment says was reconsidered. Surface a match to the user: "This resembles #87 (Out of scope: dark mode), rejected because … Does that still hold?" They may:

- **Confirm:** the new issue gets its own `Out of scope:` closing comment for the concept, listing earlier rejections since it was last reconsidered.
- **Reconsider:** comment on the latest rejection that the concept has been reconsidered, linking the new issue, which goes on to alignment.
- **Disagree:** the two are distinct, and the new issue goes on to alignment.

When a rejection's reason is lasting and concerns the project's scope or design, offer a negative ADR (`domain-modeling`). It reaches the repository through a follow-up issue that carries only records: a Task labelled `ready-for-agent`, whose brief's acceptance criteria are writing each entry. If the issue being closed records glossary terms, ADRs or project-instruction lines in its Domain notes, ask which still hold and carry those into the same follow-up. The closing comment links it.

## Aligning

While aligning (agreeing what an issue will deliver before it is implemented), write nothing to the repository or its working copy, and record on the issue tracker.

- **Allowed:** reading anything; commands that leave the repository as it was, such as existing tests, the project's own commands or `git log`; files outside the repository.
- **Implementation:** writing files in the working copy, creating branches and committing. It begins only when the user explicitly authorises it.

A proposal for tracker changes carries only tracker changes, so its approval never covers a repository change. When aligning shows the repository needs a change, open an issue for it.

### Spikes

When a decision needs evidence that only new code can produce, propose a spike and wait for the user's say-so. A spike:

1. Answers one question within a time box.
2. Runs in a detached worktree beside the repository, `git worktree add --detach ../<repo>-spike-<issue>`, unless the project's instructions name another place.
3. Posts its answer as a comment on the issue, then removes the worktree with `git worktree remove --force`. Only that answer is kept.

A spike that outgrows its time box becomes an issue of its own.

Checking a pull request's diff while aligning uses the same kind of worktree, at `../<repo>-pr-<issue>`, removed the same way, so the user's checkout is never switched.
