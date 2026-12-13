# almanac

The versioned record of the context an AI working environment runs with — instructions and skills — and how it is packaged and provisioned across every harness, project and machine.

## Packages

Each package is released on its own, tagged `<package>-v<version>`; its changes are in its own `CHANGELOG.md`.

### core

- `core` — the always-on instructions for every session at user level, one per concern. Each is a floor, which a project may tighten but never loosen, or a default, which a project may override.
  - `precedence` — how a project's own instructions relate to floors and defaults.
  - `authority` (floor) — each kind of action needs its own explicit authority, and only the user gives it.
  - `secrets` (floor) — keep secret values out of context, output, logs, command arguments and git.
  - `verification` (default) — check writes and report outcomes as they are.
  - `grounding` (default) — check specifics against their source.
  - `language` (default) — British English.

What makes an instruction always-on is decided in [ADR 0003](docs/adr/0003-admit-always-on-instructions-by-test.md).

Changes: [`CHANGELOG.md`](packages/core/CHANGELOG.md).

### engineering

- `grill-with-docs` — sharpen a plan or design through an interview, recording glossary terms and ADRs in an issue as they settle.
- `grilling` — stress-test a plan, decision or idea one round of questions at a time.
- `domain-modeling` — build and sharpen a project's domain model, its glossary and ADRs.

Adapted from [mattpocock/skills](https://github.com/mattpocock/skills); see [`PROVENANCE.md`](packages/engineering/PROVENANCE.md). Changes: [`CHANGELOG.md`](packages/engineering/CHANGELOG.md).

## Provision a machine

A machine installs its user-level context from a copy of one profile in [`profiles/`](profiles): `personal` or `work`. You need the APM CLI (`brew install apm`).

```sh
mkdir -p ~/.apm
curl -fsSL https://raw.githubusercontent.com/scottjamesrogers/almanac/main/profiles/<profile>/apm.yml -o ~/.apm/apm.yml
apm update -g --yes
apm compile -g
```

A profile is a guide for a kind of machine. Once copied, `~/.apm/apm.yml` is the machine's own: change it as the machine needs.

To keep a machine current, run `apm update -g --yes` and `apm compile -g` again. They pick up new patches within its pins. When a minor or major release moves a pin in the profile, move it in the machine's copy too. Fetching the profile again also does this, but it replaces the whole file, including any changes the machine has made.

Before you start, check the machine's unmanaged context: user-level skills and instruction files that no profile installs. Provisioning leaves it alone, except in two cases:

- `apm compile -g` never overwrites an unmanaged root instruction file (`~/.codex/AGENTS.md`, `~/.pi/agent/AGENTS.md`, `~/.config/opencode/AGENTS.md`), symlink or not. That harness then gets no always-on instructions from APM. Move or remove those files first. Claude Code and Copilot CLI get theirs through `~/.claude/rules/` and `~/.copilot/instructions/`, so an unmanaged `~/.claude/CLAUDE.md` stays and does not block them.
- An unmanaged skill with the same name as a package skill makes the whole install fail, and nothing changes. Other unmanaged skills are left alone.

### Try a profile without touching your home

Install into a temporary home, then run each harness with only its own config folder pointed there:

```sh
T=$(mktemp -d) && mkdir -p "$T/.apm"
curl -fsSL https://raw.githubusercontent.com/scottjamesrogers/almanac/main/profiles/<profile>/apm.yml -o "$T/.apm/apm.yml"
HOME="$T" apm update -g --yes
HOME="$T" apm compile -g
```

| Harness | Run it with | Sign-in |
|---|---|---|
| Claude Code | `CLAUDE_CONFIG_DIR="$T/.claude"` | Sign in again if it asks |
| Codex | `CODEX_HOME="$T/.codex"` | Copy `~/.codex/auth.json` into it |
| Copilot CLI | `COPILOT_HOME="$T/.copilot"` | `GH_TOKEN="$(gh auth token)"` |
| Pi | `PI_CODING_AGENT_DIR="$T/.pi/agent"` | Copy `~/.pi/agent/auth.json` into it |
| OpenCode | `XDG_CONFIG_HOME="$T/.config"`, and `opencode run --standalone`: without it, the background service keeps the real config | Unchanged; it lives under `XDG_DATA_HOME` |

To check a harness got its instructions, ask it to quote its user-level Authority instruction word for word. It should quote the `## Authority (floor)` section from `core`.

Delete `$T` when you are done, copied sign-ins included.

## Licence

MIT; see [`LICENSE`](LICENSE). Each skill taken from upstream carries its upstream licence in its own folder.
