---
name: land
description: "Merge a reviewed pull request at its full head SHA, then delete its branches and confirm its issue closed."
disable-model-invocation: true
---

Land the pull request (PR) the user passes: check it, merge it on their say-so, and clean up after it. Load the `issue-tracker` skill. Make no change to the PR's code: whatever it still needs is the `implement` skill's.

## 1. Check

Read the PR: `gh pr view <x> --json state,isDraft,headRefOid,headRefName,baseRefName,closingIssuesReferences`. It's ready to land when it's open and not a draft, and:

- **CI passed:** every check passes or is skipped (`gh pr checks <x> --json name,bucket`). A pending check hasn't passed. "no checks reported" means the PR has no CI to pass, not that a check failed; say so when you ask.
- **No review comment is open:** the PR has none of the open review comments `issue-tracker` defines.

If it isn't ready, report what failed, point to `implement` for the PR, and stop.

## 2. Ask once

Ask to merge, naming the PR, the method and the full head SHA: "merge #x by squash at `<headRefOid>`?". The method is the one the project's instructions name, or squash otherwise. Only the user's yes in this invocation authorises the merge.

## 3. Merge

Merge at the SHA the user confirmed: `gh pr merge <x> --squash --match-head-commit <headRefOid>`, with the flag for the method. If the head has moved since, the merge is refused: report it and stop.

## 4. Clean up

Once `gh pr view <x> --json state` reads `MERGED`, work from the repository's main checkout, since a worktree can't remove itself:

- **Local branch.** If a worktree holds it, remove the worktree (`git worktree remove <path>`); if the checkout is on it, switch to the base branch and `git pull --ff-only`. Then delete the branch (`git branch -D <branch>`) when its tip is the merged head SHA. A worktree with uncommitted changes, or a branch with commits that weren't merged, holds work that isn't in the merge: leave it and say so.
- **Remote branch.** Run `git fetch --prune`. If `origin/<branch>` is still there, the host didn't delete it: `git push origin --delete <branch>`.

## 5. Confirm the issue closed

Check that each issue the PR closes is closed as completed (`gh issue view <n> --json state,stateReason`). The ready label needs no removal.

You're done when the PR is merged, no branch of it is left locally or on the remote, and every issue it closes is closed, or you've reported which branch or issue isn't.
