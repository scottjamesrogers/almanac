---
name: implement
description: "Implement a ready issue through to a pull request, or address the review comments and failing CI on a pull request."
disable-model-invocation: true
---

Implement the work the user passes: a ready issue, or a pull request (PR).

Fetch it from the project's issue tracker (load the `issue-tracker` skill) and state its title before starting. If the reference is ambiguous, ask. An issue whose linked PR is already open is that PR: say so, and work on the PR's branch, never a second one.

## 1. Confirm once

Ask one confirmation, naming each action and the branch:

- for an issue: "implement #n, push `<branch>`, open a PR, and comment on #n for any correction to its agreed wording";
- for a PR: "address N review comments and failing CI on #x, push to `<branch>`", naming only what the PR has. Its review comments are its open review comments, as `issue-tracker` defines them.

Say in the same message whether the work runs in place or in a worktree (step 2). Once the user confirms, run to the end without further prompts.

## 2. Branch

The work runs:

- **in place** when the checkout is clean and on the default branch;
- **otherwise in a worktree** at `../<repo>-<n>`, numbered by the issue, or by the PR when it closes none. Never stash, commit or switch away from work that isn't yours;
- **always in a worktree** when the project's instructions or the user say so.

For an issue, create a branch linked to it from the default branch, named `<n>-<slug>` with a few words of its title. On GitHub: `gh issue develop <n> --base <default> --name <n>-<slug> --checkout`, adding `--worktree ../<repo>-<n>` for a worktree. Where the tracker can't link a branch, create `<n>-<slug>` from the default branch with git.

For a PR, work on its branch: `gh pr checkout <x>` in place, or `git worktree add ../<repo>-<n> <branch>`. Where a worktree already holds the branch, work there.

## 3. Build

For a Bug, load the `diagnosing-bugs` skill. For a PR, the work is each of its review comments and each failing check, read from the check's log.

Write to the repository, with the change, any glossary terms, ADRs and project-instruction lines recorded on the issue that aren't there yet, where and in the formats `domain-modeling` gives.

Before you change behaviour, load the `tdd` skill.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

Once done, commit your work to the branch.

## 4. Review loop

Load the `code-review` skill to review the changes since the base branch, with the issue as the spec, or for a PR that closes none, its body and review comments. An issue's spec is its brief together with the corrections to its agreed wording already recorded on the issue and in the PR body, on every pass and on any later run on the PR. Run both axes in sub-agents, each with a fresh context on every pass. Fix and commit every finding you agree with, except on agreed wording (the text the issue's brief gives word for word). Review again only after fixing a material finding (one its reviewer doesn't call a judgement call) or a defect in agreed wording (below). Fixing a defect starts another pass even when its reviewer called it a judgement call. Run at most three passes, and fix what the third finds too.

Load the `domain-modeling` skill and sort each finding on agreed wording by the defect tests it gives. Fix and commit a defect, and record it with the old text, the new text and the test it fails: for an issue, in a comment on the issue; for a PR, as step 5 says. Never edit the issue's body. Decline any other finding on agreed wording, since it reopens a choice made in alignment or is taste. If you can't tell whether a finding is a defect, decline it and note it as a possible defect.

Note each finding you decline with its reason, and each fix made after the last pass, which no pass reviewed. Without sub-agents, review inline, and say so in the PR body.

## 5. Hand over

For an issue, push the branch and open a PR against the default branch, ready for review rather than a draft. Write its body with the `pr` skill; it closes the issue on merge (`Closes #n` on GitHub) and lists each declined finding with its reason, and each fix made after the last pass, which no pass reviewed. Under "Corrections to agreed wording" it lists each correction with its old text, new text and test, and under "Possible defects" each possible defect with its reason, in place of listing it with the declined findings.

For a PR, push to its branch, and add to its body any declined findings with their reasons; any fixes made after the last pass, which no pass reviewed; and any corrections to agreed wording and possible defects. Reply to each review comment with what changed or why not. A correction to agreed wording also goes in the reply to the review comment that raised it, if one did. On GitHub, reply to a review thread through `gh api repos/{owner}/{repo}/pulls/<x>/comments/<id>/replies -f body=<reply>`, with the id of the thread's first comment, and any other comment with `gh pr comment`. Leave resolving threads to the user.

You're done when, for an issue, its PR is open for review, or, for a PR, its branch is pushed and every review comment has a reply, and you've given the user the PR's link. Merging is the user's, with the `land` skill.
