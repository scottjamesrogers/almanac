# Changelog

## 2.0.0

- Remove the stub instruction that named the almanac context loaded at user level.
- Add six always-on instructions, each marked a floor or a default (ADR 0003):
  - `precedence`: how a project's own instructions relate to user-level floors and defaults.
  - `authority` (floor): each kind of action needs its own explicit authority, hard-to-reverse steps need explicit approval, and only the user gives either.
  - `secrets` (floor): keep secret values out of context, output, logs, command arguments and git, and stop if retrieval fails.
  - `verification` (default): check writes, quote only output received, report fallbacks, and stop repeating a failing approach.
  - `grounding` (default): check specifics against their source.
  - `language` (default): British English.

## 1.0.0

- Add `core`, a stub always-on instruction that names the almanac context loaded at user level.
