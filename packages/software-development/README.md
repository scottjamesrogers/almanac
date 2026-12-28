# software-development

The workflow these skills follow isn't novel: its upstream is `mattpocock/skills` (see [`PROVENANCE.md`](PROVENANCE.md)). What it does is run every piece of work through the project's issue tracker, from aligning an issue to merging its pull request, so it stays small and focused. It's built for several agents working at once on one machine: when the checkout is busy, `implement` works in a worktree of its own.

Whether it fits your project comes down to two things:

- **The issue tracker** can be GitHub Issues; Linear, whose statuses map onto the package's states; or another tracker, through the fallbacks `issue-tracker` gives for some features a tracker lacks. For states or wording of your own, replace `issue-tracker` (below).
- **Pull requests must be on GitHub.** `implement` on a pull request, and `land`, use the GitHub command-line tool, and `land` confirms an issue closed only on GitHub Issues.

## The skills you start

| You want to | Run | Effect on the issue |
|---|---|---|
| Decide what to work on next | `triage` | Only the links, closures and comments you confirm |
| Find refactors worth doing | `improve-codebase-architecture` | An issue is opened or named for the one you pick, for you to `align` |
| Agree what an issue delivers | `align` | It becomes ready, is split into child issues, or is closed |
| Build it | `implement` on the issue | A linked branch, then a pull request, and a comment for any correction to its agreed wording |
| Deal with review comments or failing CI | `implement` on the pull request | The pull request is updated |
| Merge it | `land` | Done |

Work that starts in conversation becomes an issue first ([ADR 0007](docs/adr/0007-start-every-piece-of-work-as-an-issue.md)). The agent loads the other skills itself when they apply, and you can ask for any of them by name.

## States

An issue's states, and how each shows on the tracker, are defined in [`issue-tracker`](skills/issue-tracker/SKILL.md).

## Another tracker or state model

If `issue-tracker`'s conventions don't suit your tracker, or you want states and wording of your own:

1. Install the package with a [`skills:`](https://microsoft.github.io/apm/reference/manifest-schema/#412-object-form) list that leaves out `issue-tracker`.
2. Add a project skill named `issue-tracker` that covers what the other skills ask of it, using the package's [`issue-tracker`](skills/issue-tracker/SKILL.md) as the reference.

Three things to know:

- Without the `skills:` list, APM refuses the install, because your skill's name clashes with the package's.
- `skills:` lists only the skills to include, so a skill added in a later release isn't installed until you add it to the list. Check the [changelog](CHANGELOG.md) before you move your pin.
- No example list is given here, because it would change with every minor release.
