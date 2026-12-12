# almanac

The versioned record of the context an AI working environment runs with — instructions and skills — and how it is packaged and provisioned across every harness, project and machine.

## Working agreement

- Decide before building: align in an issue using the `grill-with-docs` skill, and write ADRs and glossary terms to the repo only when that issue is implemented.
- Skills taken from upstream stay as close to upstream as possible. Record every edit and the pinned commit in the package's `PROVENANCE.md`.
- Write always-on instructions without `applyTo`, so they reach every harness.
- Edit skills only under `packages/`; `.claude/skills/` and `.agents/skills/` are installed copies, refreshed by `apm install`.
- This repository is public. Never add work content or private personal details.
