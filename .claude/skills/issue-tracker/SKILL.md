---
name: issue-tracker
description: Conventions for a project's issue tracker - which tracker it is, its triage labels, and whether pull requests are triaged. Load it before reading from or writing to the tracker.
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
