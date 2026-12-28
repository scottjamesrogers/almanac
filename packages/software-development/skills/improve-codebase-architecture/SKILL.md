---
name: improve-codebase-architecture
description: Scan a codebase for deepening opportunities, present a shortlist in chat, then hand whichever one you pick to align.
disable-model-invocation: true
---

# Improve Codebase Architecture

Surface architectural friction and propose **deepening opportunities**: refactors that turn shallow modules into deep ones. The aim is testability and AI-navigability.

This command is _informed_ by the project's domain model and built on a shared design vocabulary:

- Load the `codebase-design` skill for the architecture vocabulary (**module**, **interface**, **depth**, **seam**, **adapter**, **leverage**, **locality**) and its principles (the deletion test, "the interface is the test surface", "one adapter = hypothetical seam, two = real"). Use these terms exactly in every suggestion, and don't drift into "component," "service," "API," or "boundary."
- The domain language in `GLOSSARY.md` gives names to good seams; ADRs in `docs/adr/`, and those recorded in open issues that haven't reached the repository yet, record decisions this command should not re-litigate.

## Process

This is aligning: write nothing to the repository or its working copy. Use the project's issue tracker for any records (load the `issue-tracker` skill for what that allows). Find facts within that boundary, and hold any sub-agent that finds them to it; a fact that needs new code is a spike.

### 1. Explore

**Scope before you scan: YAGNI.** Deepening a module pays off by making future changes to it easier, so put extra weight on the parts of the codebase that have recently changed. Decide *where* to look before you look:

- If the user named a direction (a module, a subsystem, a pain point), take it, and skip the inference below.
- Otherwise, walk back a good stretch of the commit history (`git log --oneline --name-only`) to find the codebase's hot spots, the files and areas that keep coming up, and let those paths pull your attention first without ruling out quieter areas. If the changes are scattered with no clear hot spot, widen the net.

Read the project's domain glossary (`GLOSSARY.md`) and any ADRs in the area you're touching first, including those recorded in open issues on the project's issue tracker (load the `issue-tracker` skill) that haven't reached the repository yet.

Then spawn a sub-agent with a fresh context window to walk the codebase, or walk it yourself if you can't and say so. Don't follow rigid heuristics; explore organically and note where you experience friction:

- Where does understanding one concept require bouncing between many small modules?
- Where are modules **shallow**, with an interface nearly as complex as the implementation?
- Where have pure functions been extracted just for testability, but the real bugs hide in how they're called (no **locality**)?
- Where do tightly-coupled modules leak across their seams?
- Which parts of the codebase are untested, or hard to test through their current interface?

Apply `codebase-design`'s **deletion test** to anything you suspect is shallow: Imagine deleting the module. If complexity vanishes, it was a pass-through. If complexity reappears across N callers, it was earning its keep.

### 2. Present candidates in chat

Present the shortlist directly in chat as Markdown. Do not create a separate report file, launch a browser, or require a report-specific renderer or CDN asset. Add a small plain-text sketch only if it helps.

For each candidate, list:

- **Files**: which files/modules are involved
- **Problem**: why the current architecture is causing friction
- **Solution**: plain English description of what would change, leaving interface design to `align`
- **Benefits**: expected gains in locality, leverage or testing
- **Recommendation strength**: one of `Strong`, `Worth exploring`, `Speculative`

If there are candidates, end with a **Top recommendation**: which one you'd tackle first and why.

**Use GLOSSARY.md vocabulary for the domain, and the `codebase-design` skill's vocabulary for the architecture.** If `GLOSSARY.md` defines "Order," talk about "the Order intake module," not "the FooBarHandler," and not "the Order service."

**ADR conflicts**: if a candidate contradicts an existing or proposed ADR, only surface it when the friction is real enough to warrant revisiting the ADR. Flag the conflict in the candidate's entry and explain why it's worth revisiting. Don't list every theoretical refactor an ADR forbids.

If the shortlist is empty, say so. Otherwise, ask the user: "Which of these would you like to explore?"

### 3. Hand over to `align`

Once the user picks a candidate, open or name an issue for it, with its shortlist entry as context: use the issue the user names; if there is none, ask before opening one. Then hand it to the `align` skill, which is user-invoked: tell the user to run it on that issue. Aligning it settles the constraints, the shape of the deepened module, what sits behind the seam and what tests survive.

Done when the user has the issue to run `align` on.

**User rejects a candidate with a load-bearing reason?** Offer an ADR, framed as: _"Want me to record this as an ADR so future architecture reviews don't re-suggest it?"_ Only offer when the reason would actually be needed by a future explorer to avoid re-suggesting the same thing; skip ephemeral reasons ("not worth it right now") and self-evident ones. If the user accepts, ask to open an issue of its own that carries just the ADR, rather than recording it in the issue the user named: the follow-up that carries only records, as `issue-tracker` describes. Implementing it writes the ADR.
