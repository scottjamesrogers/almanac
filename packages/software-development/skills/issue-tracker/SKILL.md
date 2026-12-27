---
name: issue-tracker
description: Conventions for a project's issue tracker - which tracker it is, its triage labels, whether pull requests are triaged, and what aligning may write. Load it before reading from or writing to the tracker.
---

The issue tracker is the remote service where the project's issues live, such as GitHub Issues or Linear. These conventions hold for any tracker. Operate it with its own tools.

## Which tracker

The project's own instructions name its issue tracker. If they don't, ask the user which tracker to use, then offer to add one line naming it to the project's instructions. Don't infer the tracker from the git remote.

Work only in the tracker the project names. Before the first change of a session, confirm you are pointed at it: a fork or a default can point elsewhere.

## Triage labels

Skills use five triage roles. Each role's label has the role's name, unless the project's instructions map it to another.

| Role | Meaning |
| --- | --- |
| `needs-triage` | A maintainer needs to evaluate it |
| `needs-info` | Waiting on the reporter for more information |
| `ready-for-agent` | Fully specified, ready for an agent to work on unattended |
| `ready-for-human` | Needs a human to implement |
| `wontfix` | Will not be actioned |

An issue is ready when it carries `ready-for-agent` or `ready-for-human`. If the tracker lacks a label a skill needs, ask the user before creating it.

## Pull requests

Pull requests are not triaged unless the project's instructions say external pull requests are a request surface. A pull request is external when its author isn't an owner, member or collaborator of the project.

## Closing

To close an item with a reason, post the reason as a comment first, then close it.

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
