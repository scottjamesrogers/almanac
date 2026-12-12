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
Guidance every **Harness** loads in every session, as opposed to a skill, which loads only when relevant.
_Avoid_: Rule, global prompt, global context

**Unmanaged context**:
User-level context on a machine that no **Profile** installs, such as a skill or instruction file written by hand. Provisioning leaves it alone unless it blocks or clashes with a **Package**.
_Avoid_: Hand-written, local, custom context
