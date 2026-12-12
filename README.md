# almanac

The versioned record of the context an AI working environment runs with — instructions and skills — and how it is packaged and provisioned across every harness, project and machine.

## Packages

Each package is released on its own, tagged `<package>-v<version>`; its changes are in its own `CHANGELOG.md`.

### core

- `core` — an always-on instruction for every session at user level. For now it is a stub: ask a harness which almanac context is loaded, and it answers `core`.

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

Run the same commands to keep a machine current. They pick up new patches, and a pin that a minor or major release has moved in the profile.

Before you start:

- `apm compile -g` never overwrites a root instruction file you wrote yourself (`~/.codex/AGENTS.md`, `~/.pi/agent/AGENTS.md`, `~/.config/opencode/AGENTS.md`), symlink or not. That harness then gets no always-on instructions from APM. Move or remove those files first. Claude Code and Copilot CLI get theirs through `~/.claude/rules/` and `~/.copilot/instructions/`, so a hand-written `~/.claude/CLAUDE.md` stays and does not block them.
- Skills you wrote yourself are left alone, unless one has the same name as a package skill: then the whole install fails and nothing changes.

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

Delete `$T` when you are done, copied sign-ins included.

## Licence

MIT; see [`LICENSE`](LICENSE). Each skill taken from upstream carries its upstream licence in its own folder.
