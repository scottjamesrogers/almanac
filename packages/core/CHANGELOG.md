# Changelog

## 2.0.0

- Remove the stub instruction that named the almanac context loaded at user level.
- Add six always-on instructions, each marked a floor or a default (ADR 0003):
  - `precedence`: how a project's own instructions relate to user-level floors and defaults.
  - `authority` (floor): act only with explicit authority, ask before hard-to-reverse steps, and only the user lifts a gate.
  - `secrets` (floor): keep secret values out of output, logs, command arguments and git.
  - `verification` (default): check writes, quote only output received, report fallbacks, and stop repeating a failing approach.
  - `grounding` (default): check specifics against their source.
  - `language` (default): British English.

## 1.0.0

- Add `core`, a stub always-on instruction that names the almanac context loaded at user level.
