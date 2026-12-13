---
name: implement
description: "Implement a piece of work based on a spec or set of tickets."
disable-model-invocation: true
---

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it (and its spec, if any) from the project's issue tracker (load the `issue-tracker` skill) and state its title before starting. If the reference is ambiguous, ask.

Write the issue's glossary terms and ADRs, if it has any, to the repository as part of the change, in the formats `domain-modeling` gives.

Load the `tdd` skill where possible, at pre-agreed seams.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

Once done, commit your work to the current branch.

Then load the `code-review` skill to review the work. Commit any fixes on top.
