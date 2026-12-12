# almanac

The language of the agent context this repository versions and delivers.

## Language

**Harness**:
An agent tool that loads context, such as Claude Code, Codex, Copilot CLI, OpenCode or Pi.
_Avoid_: Agent, client, runtime

**Package**:
A folder under `packages/` that installs as one unit of agent context: skills, always-on instructions, or both.
_Avoid_: Bundle, module

**Profile**:
The manifest of **Packages** one machine installs for every **Harness**, kept at `profiles/<machine>/apm.yml`.
_Avoid_: Machine config, environment

**Always-on instruction**:
Guidance every **Harness** loads in every session, as opposed to a skill, which loads only when relevant.
_Avoid_: Rule, global prompt
