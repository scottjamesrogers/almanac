# Out-of-Scope Knowledge Base

A rejected feature request is recorded on the project's issue tracker, in the comment that closes it. These comments serve two purposes:

1. **Institutional memory**: why a feature was rejected, so the reasoning isn't lost when the issue is closed
2. **Deduplication**: when a new issue comes in that matches a prior rejection, the skill can surface the previous decision instead of re-litigating it

## The closing comment

After the triage disclaimer, the comment opens with `Out of scope: <concept>`. It names the **concept**, not the issue: every issue requesting the same thing is closed under the same concept name, and the latest one lists the others under "Prior requests".

The comment should be written in a relaxed, readable style, more like a short design document than a database entry. Use paragraphs, code samples, and examples to make the reasoning clear and useful to someone encountering it for the first time.

```markdown
Out of scope: dark mode

This project does not support dark mode or user-facing theming.

## Why this is out of scope

The rendering pipeline assumes a single color palette defined in
`ThemeConfig`. Supporting multiple themes would require:

- A theme context provider wrapping the entire component tree
- Per-component theme-aware style resolution
- A persistence layer for user theme preferences

This is a significant architectural change that doesn't align with the
project's focus on content authoring. Theming is a concern for downstream
consumers who embed or redistribute the output.

```ts
// The current ThemeConfig interface is not designed for runtime switching:
interface ThemeConfig {
  colors: ColorPalette; // single palette, resolved at build time
  fonts: FontStack;
}
```

## Prior requests

- #42: "Add dark mode support"
- #87: "Night theme for accessibility"
```

### Naming the concept

Use a short, descriptive name for the concept: "dark mode", "plugin system", "GraphQL API". The name should be recognizable enough that someone searching the tracker understands what was rejected without opening the issue.

### Writing the reason

The reason should be substantive: not "we don't want this" but why. Good reasons reference:

- Project scope or philosophy ("This project focuses on X; theming is a downstream concern")
- Technical constraints ("Supporting this would require Y, which conflicts with our Z architecture")
- Strategic decisions ("We chose to use A instead of B because...")

The reason should be durable. Avoid referencing temporary circumstances ("we're too busy right now"); those aren't real rejections, they're deferrals.

## When to check for prior rejections

During triage (Step 1: Gather context), search the tracker's closed `wontfix` issues for closing comments that open with `Out of scope:`. Go by the latest rejection of each concept; it lists the earlier ones. When evaluating a new issue:

- Check if the request matches an existing out-of-scope concept
- Matching is by concept similarity, not keyword: "night theme" matches "Out of scope: dark mode"
- Skip a rejection that has since been reconsidered: a later comment on it says so
- If there's a match, surface it to the maintainer: "This is similar to #87 (out of scope: dark mode). We rejected this before because [reason]. Do you still feel the same way?"

The maintainer may:

- **Confirm**: the new issue gets its own `Out of scope:` closing comment for the same concept, listing the earlier rejections under "Prior requests", then is closed
- **Reconsider**: comment on the latest rejection that the concept has been reconsidered, linking the new issue, which proceeds through normal triage
- **Disagree**: the issues are related but distinct, proceed with normal triage

## When to record a rejection

Only when an **enhancement** (not a bug) is *rejected* as `wontfix`. This applies to enhancement PRs exactly as it does to issues: a rejected PR is recorded the same way so the same request doesn't return as fresh code.

Do **not** record a rejection when something is closed as `wontfix` because it's **already implemented**. That's a built feature, not a rejected one; recording it would poison the dedup checks with false rejections. Instead, the closing comment points to where the feature already lives, without an `Out of scope:` opening.

The flow:

1. Maintainer decides a feature request is out of scope
2. Search for earlier rejections of the same concept
3. Post the closing comment: `Out of scope: <concept>`, the decision, the reason, and any earlier rejections under "Prior requests"
4. Close the issue with the `wontfix` label

## Reconsidering a rejection

If the maintainer changes their mind about a previously rejected concept:

- Comment on the latest rejection of the concept that it has been reconsidered, linking the issue that reconsiders it
- The skill does not need to reopen old issues; they're historical records
- The new issue that triggered the reconsideration proceeds through normal triage
