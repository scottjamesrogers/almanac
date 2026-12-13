# Provenance

## Origin

`proportionate-engineering` is almanac's own skill, not from upstream. It is adapted from the copy in the earlier skills home's `agent-kit`, which was not under version control, so there is no repository or commit to pin. Decided in #22.

## Adaptations from the earlier skills home

1. **Context-neutral.** A project's or organisation's own standards and objectives come first, and the skill sizes work beyond them to its audience, lifespan and stakes. Its budget, rungs and tiers are starting points those standards override. The framing for a single user's personal tooling is gone.
2. **How much to build.** The guidance from #17 is folded in: robustness scales with audience and lifespan; security scales with privilege and data sensitivity whatever the audience; layer early and extract late; defer speculative capabilities with a recorded trigger; prefer simple mechanisms and state the scale assumption that makes them enough; give anything that installs, migrates or holds data a rollback path in proportion to the data's value.
3. **The ladder.** The list of preferred tools becomes a ladder from something already there up through prose, a script, a CLI, MCP and a remote service to a native extension, each rung climbed only on the evidence it names. The skill chooses a form; it does not say how to build one.
4. **Stands alone.** References to the `service-repo` standard are gone, and the tiers state their requirements in the skill's own words.
5. **Risks are properties of what gets built.** The secrets bullet is gone, since the `secrets` floor covers it, and with it the named secret stores. What remains is about the built thing: a dry run for anything that deletes, sends or publishes, a rollback path for anything holding data, and fetched content treated as data. The agent's own actions stay with the `authority` floor.
6. **Generic worked example.** The example keeps its chain and its lesson without the details of the setting it came from.
7. **Short description.** The description names three triggers in 155 characters, since some harnesses load every description in every session. The examples of prerequisites and the list of forms live in the body.
