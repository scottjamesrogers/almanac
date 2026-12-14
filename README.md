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

### software-development

Skills for taking a change in a code repository from idea to merged pull request. Intended for project level. A project that wants only some of the skills lists them with `skills:` on the dependency.

- `grill-with-docs` — sharpen a plan or design through an interview, recording glossary terms and ADRs in an issue as they settle.
- `grilling` — stress-test a plan, decision or idea one round of questions at a time.
- `domain-modeling` — build and sharpen a project's domain model, its glossary and ADRs.
- `to-spec` — turn the conversation into a spec on the project's issue tracker.
- `to-tickets` — break a plan or spec into tracer-bullet tickets, each declaring what blocks it.
- `triage` — move issues through the triage labels, verifying them and writing agent-ready briefs.
- `implement` — build a piece of work from a spec or tickets, test-first where possible, then review it.
- `tdd` — build features or fix bugs test-first.
- `codebase-design` — the shared vocabulary for designing deep modules.
- `improve-codebase-architecture` — scan a codebase for chances to deepen modules, then grill through the one you pick.
- `diagnosing-bugs` — a diagnosis loop for hard bugs and performance regressions.
- `code-review` — review the changes since a fixed point against the project's standards and the spec.
- `pr` — write a pull request description.
- `issue-tracker` — which issue tracker a project uses, its triage labels and whether pull requests are triaged. The project's own instructions name the tracker; if they don't, the skill asks.

Adapted from [mattpocock/skills](https://github.com/mattpocock/skills), except `issue-tracker`; see [`PROVENANCE.md`](packages/software-development/PROVENANCE.md). Changes: [`CHANGELOG.md`](packages/software-development/CHANGELOG.md). Until 2.0.0 this package was called `engineering`.

### steering

Skills that improve the agent's own instructions and skills. Intended for user level, as both profiles install it.

- `retro` — review a session and suggest improvements to the agent's environment, such as its instructions, checks and tools.
- `writing-for-agents` — how to write a skill, an `AGENTS.md` or any other document an agent reads.

Adapted from [mattpocock/skills](https://github.com/mattpocock/skills); see [`PROVENANCE.md`](packages/steering/PROVENANCE.md). Changes: [`CHANGELOG.md`](packages/steering/CHANGELOG.md).

### delegation

Skills that pass work to another agent. Intended for user level, as both profiles install it.

- `handoff` — compact the conversation into a document another agent can pick the work up from.

Adapted from [mattpocock/skills](https://github.com/mattpocock/skills); see [`PROVENANCE.md`](packages/delegation/PROVENANCE.md). Changes: [`CHANGELOG.md`](packages/delegation/CHANGELOG.md).

### scoping

Skills that decide how much to build before building it. Intended for user level, as both profiles install it.

- `proportionate-engineering` — size work to its audience, lifespan and stakes, within the project's or organisation's own standards, and choose what form a capability takes.

Changes: [`CHANGELOG.md`](packages/scoping/CHANGELOG.md).

A package contains every skill its skills load, and no package depends on another; see [ADR 0004](docs/adr/0004-keep-each-package-self-contained.md).

## Provision a machine

A machine installs its user-level context from a copy of one profile in [`profiles/`](profiles): `personal` or `work`. You need the APM CLI; see [APM's installation guide](https://microsoft.github.io/apm/getting-started/installation/).

```sh
mkdir -p ~/.apm
curl -fsSL https://raw.githubusercontent.com/scottjamesrogers/almanac/main/profiles/<profile>/apm.yml -o ~/.apm/apm.yml
apm update -g --yes
apm compile -g
```

A profile is a guide: once copied, `~/.apm/apm.yml` is the machine's own. To keep it current, run the last two commands again, and when the profile moves a pin, move it in the copy. `apm list` shows what reached each harness, and whether each copy is locked, modified, missing or untracked.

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

To see what each harness got, run `HOME="$T" apm list`. To check a harness loads its instructions, ask it to quote its user-level Authority instruction word for word. It should quote the `## Authority (floor)` section from `core`.

Delete `$T` when you are done, copied sign-ins included.

## Remove almanac from a machine

Uninstall each package in `~/.apm/apm.yml`:

```sh
apm uninstall -g scottjamesrogers/almanac/packages/<package>
```

This removes the packages' skills, and the user-level always-on instructions of Claude Code and Copilot CLI. Codex, Pi and OpenCode keep theirs, so move aside each of `~/.codex/AGENTS.md`, `~/.pi/agent/AGENTS.md` and `~/.config/opencode/AGENTS.md` that starts with `<!-- Generated by APM CLI`. Then `apm list` should report no copies from APM packages.

## Switch a project to package skills

A project that keeps its own copies of shared skills, under `.agents/skills/`, `.claude/skills/` or `skills/`, switches to a package in its own repository. Start with each copy whose name matches a skill in the package:

1. Compare it with the package's version, at the release you will install.
2. Sort each difference in the project's copy:
   - An edit worth having in every project: propose it for the package in an almanac issue.
   - An edit only this project needs: keep it as a project skill under another name, so it stays the project's own.
   - Anything else: drop it.
3. Remove the copy. An unmanaged skill with the same name as a package skill makes the whole install fail, and nothing changes.

If the machine's profile installs the package at user level, stop there: the project relies on that install rather than adding the package, so no skill is installed at both levels ([ADR 0004](docs/adr/0004-keep-each-package-self-contained.md)). Otherwise, add it to the project's `apm.yml`, whole or as a subset of its skills:

```yaml
# Keep only the harnesses the project uses:
targets: [claude, codex, copilot, opencode, pi]
dependencies:
  apm:
    # The whole package:
    - scottjamesrogers/almanac/packages/software-development#2.0.x
    # Or only some of its skills, still following the range:
    - git: scottjamesrogers/almanac
      path: packages/software-development
      ref: 2.0.x
      skills: [grilling, domain-modeling]
```

Run `apm install`, and commit `apm.yml`, `apm.lock.yaml`, the installed skill files and the `apm_modules/` entry that APM adds to `.gitignore`. In CI, [`apm audit --ci`](https://microsoft.github.io/apm/reference/cli/audit/) checks the installed files against `apm.lock.yaml`.

Two more steps, where they apply:

- Name the project's issue tracker in its own instructions, such as `AGENTS.md`. Otherwise `issue-tracker` asks the user which tracker to use.
- APM never overwrites a hand-written `AGENTS.md`, so Codex, Pi and OpenCode get no package instructions in that project. To let it write them, set `compilation.agents_md.mode: managed_section` in `apm.yml` and add `<!-- apm:start -->` and `<!-- apm:end -->` to `AGENTS.md` where they should go. Claude Code and Copilot CLI are not affected.

After the switch, change a package skill in almanac, not in the project. APM keeps an installed copy that was edited by hand, with a warning, and doesn't restore it.

## Licence

MIT; see [`LICENSE`](LICENSE). Each skill taken from upstream carries its upstream licence in its own folder.
