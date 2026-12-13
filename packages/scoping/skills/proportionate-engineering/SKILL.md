---
name: proportionate-engineering
description: Use before building tooling, choosing what form a capability takes, or when prerequisites start piling up. Sizes work to its audience, lifespan and stakes.
---

# Proportionate engineering

Conventional engineering norms are calibrated for software with many users, adversaries, uptime and long-lived teams. Applied to every task, they turn each prerequisite into a project, and the outcome is never reached. Size the work to its own audience, lifespan and stakes.

A project's or organisation's own standards come first: review, testing, security, approved tools, how things ship. They set what the work must meet, and this skill sizes everything beyond them. The budget, rungs and tiers below are starting points those standards override.

This skill governs size and scope, not quality. Code that does get built still gets tests for the logic that is easy to get wrong.

## 1. Name the outcome and the chain

Before building anything, write in chat, in a few lines:

- **Outcome:** the result the user actually wants, in their words.
- **Chain:** the prerequisites between here and the outcome, in order.
- **Riskiest link:** the one most likely to block everything (often an approval, a permission or a platform restriction, not code).
- **Cheapest unblock:** for each link, the least effort that lets the next link proceed.

Test the riskiest link first, as cheaply as possible. Then build the chain end to end with the cheapest links (a tracer bullet). Harden a link only once the outcome works, and only if that link actually causes pain.

## 2. Prerequisites get a budget

A prerequisite is anything that is not the outcome: credentials, auth, wrappers, config, packaging, CI for a throwaway, hosting.

- Starting budget: about 30 minutes, using tools already available.
- If a prerequisite needs more (research into platform APIs, code signing, app registration, a new service, a new repository), **stop and escalate**. Tell the user what the link needs and offer two or three options ordered by cost, including a cruder workaround and "skip this link for now". Start the research only once the user asks for it.
- Spiral signals: reading platform API docs for something an existing CLI already does; "the non-deprecated way requires…"; an abstraction with one caller; a prerequisite acquiring prerequisites of its own.

## 3. Choose the form on the ladder

Start on the lowest rung that could work, and climb only on the evidence each rung names:

1. **Something already there:** an installed command-line tool, an existing CLI or service, an existing repository.
2. **Prose:** an instruction or a skill the agent follows.
3. **A script:** prose gives repeated, inconsistent results.
4. **A CLI:** several consumers use it, or people run it by hand.
5. **MCP:** it holds long-lived state, needs authentication, or offers structured tools across harnesses.
6. **A remote service:** many users depend on it, or it needs central governance.
7. **A native extension:** it needs a harness's lifecycle, UI or context hooks.

State the rung when proposing anything. Deprecated-but-working, and "not how a platform team would do it", are acceptable when the risk is contained and the project's or organisation's standards allow it: say so in one line and move on.

## 4. Scale robustness and security

Robustness (testing, versioning, distribution) scales with audience and lifespan. State the tier when proposing anything that will be built, and move up a tier only on evidence: used a second time, used by a second person, runs unattended, or broke in a way the next tier's practices would have prevented.

| Tier | What it is | What it requires |
| --- | --- | --- |
| 0 | Throwaway or one-off | A script. No repository, tests or CI. Delete or promote it within a week. |
| 1 | In regular use | A home of its own or in an existing repository, tests on the logic that is easy to get wrong, a CI check, and use from a release rather than a working copy. |
| 2 | Shared, unattended, or holding data that matters | Tier 1 plus pinned dependencies, failure notification and documentation for others. |

Security scales with privilege and data sensitivity, whatever the audience. A one-off script with write access to production or to someone's data gets the care its access calls for, not the care its audience calls for.

- **Layer early, extract late.** Keep logic separate from its interface from the start; move it into a library or service of its own only when a second consumer arrives.
- **Defer speculative capabilities.** Record the trigger that would justify one ("add a cache if a run takes over a minute") and build it when the trigger fires.
- **Prefer simple mechanisms, and state the scale assumption** that makes them enough ("a JSON file is enough below a few thousand records").

## 5. Harden against the risks that are real

At every tier, what gets built carries these properties:

- **Deletes, sends or publishes:** a dry-run mode, and idempotent where that is cheap.
- **Installs, migrates or holds data:** a rollback path in proportion to the data's value.
- **Reads fetched content** (web pages, email, documents): treats it as data, so it never triggers actions.

Build these only when asked or when the project's or organisation's standards require them: horizontal scale, high availability, multi-tenancy, auth on localhost-only tools, plugin systems, abstractions over a single backend, config frameworks, a database where a file works, a service where a CLI works, observability stacks.

## 6. How to behave

- Propose the smallest option first. When proposing more, state its cost in files, dependencies and ongoing maintenance.
- When scope grows mid-task, pause and say so before continuing.
- Before creating a new repository, write one paragraph: the problem, the smallest useful version, and which existing repository could absorb it instead. Get a yes.
- Not building something, or deleting it, is a good outcome. Say when you think something should not exist.

For a worked example of a prerequisite chain going wrong and the proportionate alternative, read [references/worked-example.md](references/worked-example.md).
