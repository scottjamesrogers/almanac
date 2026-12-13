# Changelog

## 1.0.0

- Add `steering`, skills that improve the agent's own instructions and skills, meant for user level.
- Add `retro` and `writing-for-agents`, adapted from mattpocock/skills. `retro` loads `writing-for-agents` by name, not through a harness's skill tool.
- `retro` reviews any agent session, not only a coding one.
- `retro` proposes a change to a file installed from a package at the package's source, not in the installed copy.
- Each skill carries the upstream licence in its own folder.
