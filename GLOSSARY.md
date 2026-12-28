# almanac

The language of the agent context this repository versions and delivers: almanac's own context. [GLOSSARY-MAP.md](./GLOSSARY-MAP.md) lists the glossary of each package that has terms of its own.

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

**Always-on budget**:
The most estimated tokens that the **Always-on instructions** a **Profile** installs may hold.
_Avoid_: Token cap, limit

**Unmanaged context**:
Context that no **Package** installs, at user level or in a project, such as a skill or instruction file written by hand. An install leaves it alone unless it clashes with a **Package**.
_Avoid_: Hand-written, local, custom context

**Project skill**:
A skill kept in a project's own repository on purpose, such as a domain skill: **Unmanaged context** that is meant to stay.
_Avoid_: Local skill, custom skill, unmanaged skill

**Upstream**:
A repository almanac takes skills from, pinned to one commit for each **Package**.
_Avoid_: Source repo, origin, third-party

**Adapted skill**:
A skill with one **Upstream** source that keeps that skill's shape (its name, purpose and steps in order), with each edit from it recorded.
_Avoid_: Tracked skill, fork

**Composed skill**:
A skill with almanac's own shape, built from parts of one or more **Upstream** skills and keeping their wording where it still fits, with each source recorded.
_Avoid_: Derived skill, fork, remix

**Own skill**:
A skill in a **Package** with no **Upstream** source.
_Avoid_: Original skill, custom skill, project skill

**User-invoked skill**:
A skill only the user starts, by its name; neither the agent nor another skill can load it.
_Avoid_: User-started skill, command, slash command, entry point
