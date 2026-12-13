# almanac

The language of the agent context this repository versions and delivers.

## Language

**Harness**:
An agent tool that loads context, such as Claude Code, Codex, Copilot CLI, OpenCode or Pi.
_Avoid_: Agent, client, runtime

**Package**:
A folder under `packages/` that installs as one unit of agent context: skills, always-on instructions, or both.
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
User-level context on a machine that no **Profile** installs, such as a skill or instruction file written by hand. Provisioning leaves it alone unless it blocks or clashes with a **Package**.
_Avoid_: Hand-written, local, custom context
