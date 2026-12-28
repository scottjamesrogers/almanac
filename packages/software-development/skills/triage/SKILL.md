---
name: triage
description: Review the backlog - what's ready, what blocks what, what overlaps or is out of scope - and say which issue to align next.
disable-model-invocation: true
---

# Triage

Review the open issues on the project's issue tracker and work out the order to deal with them. Load the `issue-tracker` skill.

Triage covers every open issue, or a subset the user names, such as a label, a parent and its children, or a list. Resolve a bare `#42` on the project's issue tracker. Given a single issue to refine, say that's alignment and name the `align` skill, then stop.

Triage keeps aligning's boundary: write nothing to the repository or its working copy, and record on the issue tracker (the `issue-tracker` skill says what that allows). Find facts within that boundary, and hold any sub-agent that finds them to it; a fact that needs new code is a spike.

## Read

Read cheaply first, as `issue-tracker` describes: list the issues in scope with their labels and links, the open pull requests and the issues they close, and the branches linked to issues. Fetch a body only when a finding depends on it. Read the project's glossary, and its ADRs, including those recorded in open issues that haven't reached the repository yet, negative ones among them.

## Report

Present one report, one line per item, with counts:

- **Frontier:** the ready issues whose blockers are all done, which can start now.
- **Dependencies:** blocked-by links to add, and stale ones, such as a link to a closed issue or one that no longer gates its issue.
- **Overlap:** issues that duplicate each other, and issues already delivered, pointing to where the behaviour lives.
- **Scope:** issues outside the project's scope, with earlier rejections of the same concept (`issue-tracker`) and any negative ADR.
- **Order:** every issue in scope in the order to deal with it, with one line of reasoning each, and which to align next.
- **Sizing:** issues that look too large for one session, or hold more than one vertical slice.
- **Work in progress:** linked branches and pull requests, flagging stale ones, with how long since their last activity.
- **Parents:** related issues worth grouping under a parent, existing or proposed.

Work priority out afresh on each run, rather than storing it.

## Write

Write only blocked-by links, parent and child links, closures and short comments, each proposed to the user and made only after they confirm. Close as `issue-tracker` describes. Leave every body as it is; changing one is alignment.

## Done

Triage is done when every issue in scope is on the frontier, blocked, needing alignment, or proposed for closure.
