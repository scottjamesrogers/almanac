# Changelog

## 2.0.0

- Rename the package from `engineering` to `software-development`. Install it from `packages/software-development`; `engineering` 1.0.0 stays installable from its tag.
- Add `code-review`, `codebase-design`, `diagnosing-bugs`, `implement`, `improve-codebase-architecture`, `pr`, `tdd`, `to-spec`, `to-tickets` and `triage`, adapted from mattpocock/skills.
- Add `issue-tracker`: which issue tracker a project uses, its triage labels and where each record goes, for any tracker. Skills that use the tracker load it in place of upstream's setup skill.
- `grill-with-docs` records in an issue on the project's issue tracker, not on the repository's remote.
- Unlike upstream, the new skills differ in four ways:
  - `code-review`, `codebase-design` and `improve-codebase-architecture` do the work directly when the harness has no sub-agents.
  - `to-spec` and `to-tickets` label what they publish `needs-triage`, not `ready-for-agent`.
  - `triage` and `improve-codebase-architecture` record glossary terms and ADRs in the issue, not in repository files; `implement` writes them to the repository with the change.
  - `triage` keeps rejection history in closing comments on the issue tracker, not in an `.out-of-scope/` directory.

## 1.0.0

- Add `grill-with-docs`, `grilling` and `domain-modeling`, adapted from mattpocock/skills.
- Each skill carries the upstream licence in its own folder.
