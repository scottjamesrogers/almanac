---
name: implement
description: "Implement a piece of work based on a spec or set of tickets."
disable-model-invocation: true
---

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it (and its spec, if any) from the project's issue tracker (load the `issue-tracker` skill) and state its title before starting. If the reference is ambiguous, ask.

Write to the repository, with the change, any glossary terms, ADRs and project-instruction lines recorded on the ticket or its spec that aren't there yet, where and in the formats `domain-modeling` gives.

Load the `tdd` skill where possible, at pre-agreed seams.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

Once done, commit your work to the current branch.

Then load the `code-review` skill to review the work. Commit any fixes on top.
