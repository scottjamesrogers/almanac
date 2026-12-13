# Admit always-on instructions by test

An always-on instruction costs context in every session of every harness, so guidance is always-on only if it passes all five of these tests:

1. It is needed at the moment of acting, where a skill might not be loaded in time.
2. It is true in every project.
3. It is stated without depending on one harness.
4. It is short enough to carry in every session.
5. It corrects something the agent gets wrong without it.

Everything else is a skill or part of a project's own instructions. The always-on instructions a profile installs are capped in tokens.

Scoped instructions (`applyTo`) are not used, because APM delivers them natively only to Claude Code and Copilot CLI and flattens or drops them elsewhere.

Harnesses load user-level and project-level instructions with no guaranteed order, so each user-level instruction is marked as a floor, which a project may only tighten, or a default, which a project may override.
