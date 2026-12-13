# Keep each package self-contained

A package contains every skill its skills load, and no package depends on another. A dependency between packages lets one install put the same skill at user level and at project level, and harnesses disagree on which copy wins, or don't say. So `grilling`, useful in any session, ships in `software-development` because development skills load it. A consumer who wants it in every session installs it alone from `software-development`, with a `skills:` subset at user level.

**Considered options**

- A general package holding `grilling`, with the development package depending on it: a project install would also bring the general package in at project level, duplicating whatever the machine has at user level.
- A general package holding `grilling`, with the development package only documenting that it needs it: breaks wherever the general package isn't installed.
