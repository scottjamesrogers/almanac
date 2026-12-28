# almanac

almanac packages instructions and skills for AI coding harnesses. You install them with [APM](https://microsoft.github.io/apm/), either for every session on a machine or for one project. Skills from other repositories are read, edited where needed and pinned here before they ship, so none reaches you unread (see [agent skill cognitive surrender](https://www.thoughtworks.com/en-gb/radar/techniques/agent-skill-cognitive-surrender)).

## Packages

| Package | Install at | What it holds |
|---|---|---|
| [`core`](packages/core) | User level | Always-on instructions for every session, each a floor or a default |
| [`software-development`](packages/software-development) | Project level | Skills that take a change in a code repository from idea to merged pull request |
| [`steering`](packages/steering) | User level | Skills that improve the agent's own instructions and skills |
| [`delegation`](packages/delegation) | User level | Skills that pass work to another agent |
| [`scoping`](packages/scoping) | User level | Skills that decide how much to build before building it |

Each package is released on its own, and its `CHANGELOG.md` says what changed. Pin a package to a minor version with `#<major>.<minor>.x`, as the profiles and the project example below do.

## Provision a machine

At user level, the packages reach every session on the machine; see [APM's guide to installing for your user account](https://microsoft.github.io/apm/consumer/choose-harnesses/#install-for-your-user-account). [Install the APM CLI](https://microsoft.github.io/apm/getting-started/installation/), then copy one of the [profiles](profiles), `personal` or `work`, and install it:

```sh
mkdir -p ~/.apm
curl -fsSL https://raw.githubusercontent.com/scottjamesrogers/almanac/main/profiles/<profile>/apm.yml -o ~/.apm/apm.yml
apm update -g --yes
apm compile -g
```

The copy at `~/.apm/apm.yml` is the machine's own. To keep it current, run the last two commands again, and when the profile moves a pin, move it in your copy too. To remove a package, see [`apm uninstall`](https://microsoft.github.io/apm/reference/cli/uninstall/).

## Adopt a package in a project

At project level, a package reaches every session in one repository. From the project's root, create `apm.yml`. Its [`targets`](https://microsoft.github.io/apm/consumer/choose-harnesses/#declare-targets) are the harnesses it installs for:

```yaml
name: my-project
version: 0.0.0
# Keep only the harnesses the project uses:
targets: [claude, codex, copilot, opencode, pi]
dependencies:
  apm:
    - scottjamesrogers/almanac/packages/software-development#5.1.x
```

Then run `apm install`, and commit `apm.yml`, `apm.lock.yaml`, and the skill folders and `.gitignore` entry the install wrote. To check the install in CI, see [APM's quickstart](https://microsoft.github.io/apm/quickstart/).

## Licence

MIT; see [`LICENSE`](LICENSE). Each skill taken from upstream carries its upstream licence in its own folder.
