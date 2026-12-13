---
name: issue-tracker
description: Conventions for a project's issue tracker - which tracker it is, its triage labels, and where each record goes. Load it before reading from or writing to the tracker.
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

An issue is ready when it carries `ready-for-agent` or `ready-for-human`. A new spec or ticket starts as `needs-triage`: publishing it doesn't make it ready, and only triage or the user does. If the tracker lacks a label a skill needs, ask the user before creating it.

## Where records go

- A spec, a ticket or a bug report is an issue. A ticket split from a spec is linked to it as a sub-issue where the tracker supports one, otherwise with `Part of <spec>` at the top of its body.
- Glossary terms and ADRs settled while aligning go in the issue body, in the formats `domain-modeling` gives. They are written to the repository when the issue is implemented.
- Triage notes, agent briefs and the reason for closing are comments on the issue. Post the reason before closing.
- Pull requests are not triaged unless the project's instructions say external pull requests are a request surface.
