# almanac

The versioned record of the context an AI working environment runs with — instructions and skills — and how it is packaged and provisioned across every harness, project and machine.

## Working agreement

- This repository uses GitHub Issues as its issue tracker.
- Decide before building: align in an issue using the `align` skill, and write ADRs and glossary terms to the repo only when that issue is implemented.
- Number ADRs in one sequence across the repository: a new ADR takes the number after the highest in any `docs/adr/`, and an ADR keeps its number when it moves.
- An adapted skill stays as close to upstream as possible, and a composed skill keeps upstream's wording where it still fits (ADR 0005). Where upstream text is wrong or incomplete for almanac, edit it there rather than adding text elsewhere that qualifies or contradicts it. Record every edit, each composed skill's sources, and the pinned commit in the package's `PROVENANCE.md`.
- Before adopting an upstream skill or moving a package's upstream pin, name in the PR anything the change adds that runs a shell command, uses the network or sends data to an outside service, writes outside the project, or lets the agent act without asking, for the maintainer to accept or decline (ADR 0009). That package's `PROVENANCE.md` says what else a pin move reviews.
- Admit an always-on instruction only if it passes the test in ADR 0003. Write it without `applyTo`, and mark a user-level one as a floor or default in its heading.
- Before opening a PR, run `uv run scripts/check.py`, which CI runs on every pull request. The always-on budget is a constant in that script: raise it only in a PR that says why.
- Edit skills only under `packages/`; `.claude/skills/` and `.agents/skills/` are installed copies, refreshed by `apm install`.
- This repository is public. Never add work content or private personal details.
- Keep the README a quick start for people using almanac: link to APM's documentation rather than restating it, and leave out what only someone maintaining almanac needs.

## Releasing a package

Each package is versioned on its own with semver, judged by the effect on the person using it (ADR 0002):

- **Major:** a skill or instruction is removed or renamed, stops being invoked as it was, or changes what it writes or where.
- **Minor:** a skill or instruction is added, or one gains behaviour without losing any.
- **Patch:** wording that leaves behaviour the same.

A package's version lives only in its tags and its changelog. Where APM requires a `version` field, write `0.0.0`.

1. In the PR that changes a package, add the entry to `packages/<name>/CHANGELOG.md` under the new version's heading.
2. For a minor or major, move every profile that uses the package to the new `<major>.<minor>.x` in the same PR.
3. When the PR merges to `main`, release from the merge commit: `gh release create <name>-v<version> --target <merge commit>`, with that version's changelog section as the notes. Never use bare `v<version>` tags, and never move a published tag.
4. If this repository installs the package, catch its own install up: move its pin in `apm.yml` for a minor or major, run `apm update`, and commit the lockfile and installed copies.
