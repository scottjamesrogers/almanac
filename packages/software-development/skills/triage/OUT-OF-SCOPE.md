# Rejection history

A rejected request is recorded on its own issue in the project's issue tracker, not in repository files. The closing comment carries the record. It serves two purposes:

1. **Institutional memory**: why a feature was rejected, so the reasoning isn't lost when the issue is closed
2. **Deduplication**: when a new issue comes in that matches a prior rejection, the skill can surface the previous decision instead of re-litigating it

## Writing the reason

The reason should be substantive: not "we don't want this" but why. Good reasons reference:

- Project scope or philosophy ("This project focuses on X; theming is a downstream concern")
- Technical constraints ("Supporting this would require Y, which conflicts with our Z architecture")
- Strategic decisions ("We chose to use A instead of B because...")

The reason should be durable. Avoid referencing temporary circumstances ("we're too busy right now"); those aren't real rejections, they're deferrals.

## Finding prior rejections

During triage (Step 1: Gather context), search the tracker's closed `wontfix` issues and pull requests. Skip any whose closing comment says the request was already implemented: those are built features, not rejections. When evaluating a new issue:

- Check if the request matches an earlier rejection
- Matching is by concept similarity, not keyword: "night theme" matches an earlier "dark mode" rejection
- If there's a match, surface it to the maintainer: "This is similar to #42. We rejected that because [reason]. Do you still feel the same way?"

The maintainer may:

- **Confirm**: the new issue is closed as `wontfix`, its closing comment linking the earlier rejection
- **Reconsider**: the new issue proceeds through normal triage, and its triage notes link the earlier rejection and say what has changed
- **Disagree**: the issues are related but distinct, proceed with normal triage

## When to record a rejection

Only when an **enhancement** (not a bug) is *rejected* as `wontfix`. This applies to enhancement PRs exactly as it does to issues: a rejected PR is recorded the same way so the same request doesn't return as fresh code.

Do **not** record a rejection when something is closed as `wontfix` because it's **already implemented**. That's a built feature, not a rejected one; the closing comment says so and points to where the feature already lives, so the dedup search skips it.

The flow:

1. Maintainer decides a feature request is out of scope
2. Search for earlier rejections of the same concept
3. Post a closing comment with the decision, the reason, and links to any earlier rejections
4. Close the issue with the `wontfix` label
