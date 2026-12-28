# almanac

The language of the agent context this repository versions and delivers.

## Language

**Harness**:
An agent tool that loads context, such as Claude Code, Codex, Copilot CLI, OpenCode or Pi.
_Avoid_: Agent, client, runtime

**Package**:
A folder under `packages/` that is released as one unit of agent context: skills, always-on instructions, or both. A consumer may install all of it or a subset of its skills.
_Avoid_: Bundle, module

**Release**:
A published version of one **Package**, named by its tag and never moved.
_Avoid_: Version (when meaning the published artefact), build

**Profile**:
A reference set of **Packages** to install for every **Harness**, kept at `profiles/<name>/apm.yml`. A machine is provisioned from a copy of the profile that suits it; no profile records the state of a machine.
_Avoid_: Machine config, environment

**Provision**:
To install a machine's user-level context for every **Harness** from a copy of a **Profile**.
_Avoid_: Rebuild, bootstrap, set up

**Always-on instruction**:
Guidance a **Harness** loads in every session within its scope (every session on a machine at user level, every session in one project at project level), as opposed to a skill, which loads only when relevant.
_Avoid_: Rule, global prompt, global context

**Floor**:
An **Always-on instruction** a project may tighten but never loosen, such as keeping secrets out of output.
_Avoid_: Guardrail (enforced by a **Harness**, not followed by the agent), hard rule

**Default**:
An **Always-on instruction** at user level that a project's own instructions may override.
_Avoid_: Preference, fallback

**Unmanaged context**:
Context that no **Package** installs, at user level or in a project, such as a skill or instruction file written by hand. An install leaves it alone unless it clashes with a **Package**.
_Avoid_: Hand-written, local, custom context

**Project skill**:
A skill kept in a project's own repository on purpose, such as a domain skill: **Unmanaged context** that is meant to stay.
_Avoid_: Local skill, custom skill, unmanaged skill

**Upstream**:
A repository almanac takes skills from, pinned to one commit for each **Package**.
_Avoid_: Source repo, origin

**Adapted skill**:
A skill with one **Upstream** source that keeps that skill's shape (its name, purpose and steps in order), with each edit from it recorded.
_Avoid_: Tracked skill, fork

**Composed skill**:
A skill with almanac's own shape, built from parts of one or more **Upstream** skills and keeping their wording where it still fits, with each source recorded.
_Avoid_: Derived skill, fork, remix

**Own skill**:
A skill in a **Package** with no **Upstream** source.
_Avoid_: Original skill, custom skill, project skill

**Issue tracker**:
The remote service where a project's issues live, such as GitHub Issues or Linear.
_Avoid_: Board, backlog, task manager, ticket system

**Alignment**:
Agreeing what an issue will deliver before it is implemented, recorded only on the **Issue tracker**.
_Avoid_: Refinement, planning, grooming

**Spike**:
A time-boxed experiment that answers one question for **Alignment**, run apart from the project's working copy, with only its answer kept, on the **Issue tracker**.
_Avoid_: Probe, prototype, proof of concept

**Brief**:
The body of an issue once **Alignment** has agreed it: what the issue will deliver, its acceptance criteria and what's out of scope, with its Domain notes. It's the one statement of the work; comments hold the history.
_Avoid_: Spec, agent brief, ticket description

**Implementation approach**:
The overall way an issue will be implemented, recorded on the **Issue tracker** at a grain the user can decide on, with its trade-offs, cost, reversibility and any departure from what was agreed. Two or three may be offered.
_Avoid_: Approach (alone), design proposal, design digest, technical spec, implementation plan

**Reach check**:
A search, made when **Alignment** records a decision that spans issues, for the delivered and aligned issues that decision touches.
_Avoid_: Impact analysis, retrofit check

**Triage**:
Ordering a project's open issues: what's ready, what blocks what, what overlaps or is out of scope, and which to align next. It refines no single issue; that's **Alignment**.
_Avoid_: Backlog grooming, prioritisation, inbound triage
