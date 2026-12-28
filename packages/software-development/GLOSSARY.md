# software-development

The language of how the `software-development` skills take a piece of work through the issue tracker, from aligning it to landing its change.

## Language

**Issue tracker**:
The remote service where a project's issues live, such as GitHub Issues or Linear.
_Avoid_: Board, backlog, task manager, ticket system

**Alignment**:
Agreeing what an issue will deliver before it is implemented, recorded only on the **Issue tracker**.
_Avoid_: Refinement, planning, grooming

**Spike**:
A time-boxed experiment that answers one question for **Alignment**, run apart from the project's working copy, with only its answer kept, on the **Issue tracker**.
_Avoid_: Probe, prototype, proof of concept

**Brief**:
The body of an issue once **Alignment** has agreed it: what the issue will deliver, its acceptance criteria and what's out of scope, with its Domain notes. It's the one statement of the work; comments hold the history.
_Avoid_: Spec, agent brief, ticket description

**Implementation approach**:
The overall way an issue will be implemented, recorded on the **Issue tracker** at a grain the user can decide on, with its trade-offs, cost, reversibility and any departure from what was agreed. Two or three may be offered.
_Avoid_: Approach (alone), design proposal, design digest, technical spec, implementation plan

**Reach check**:
A search, made when **Alignment** records a decision that spans issues, for the delivered and aligned issues that decision touches.
_Avoid_: Impact analysis, retrofit check

**Triage**:
Ordering a project's open issues: what's ready, what blocks what, what overlaps or is out of scope, and which to align next. It refines no single issue; that's **Alignment**.
_Avoid_: Backlog grooming, prioritisation, inbound triage
