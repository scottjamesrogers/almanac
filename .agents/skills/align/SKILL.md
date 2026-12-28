---
name: align
description: Align one issue into a brief an agent can implement unattended, and mark it ready.
disable-model-invocation: true
---

# Align

Align one issue on the project's issue tracker: agree what it will deliver, then rewrite its body as the **brief** an agent implements unattended. Load the `grilling`, `domain-modeling` and `issue-tracker` skills and apply them together.

This is aligning: write nothing to the repository or its working copy, and record on the project's issue tracker (`issue-tracker` says what that allows). Find facts within that boundary, and hold any sub-agent that finds them to it; a fact that needs new code is a spike.

## The issue

Align the issue the user names, which may be a parent. Resolve a bare `#42` on the project's issue tracker. If there's none, the work is captured as one issue: ask before opening it.

Read its body, comments, labels and links, and its parent and children if it has them. Parse earlier alignment notes so you don't re-ask resolved questions. Explore the codebase using the project's glossary, respecting ADRs in the area, including those recorded in open issues that haven't reached the repository yet.

## Who decides

In `grilling`'s terms, the user's decisions are intent, scope, direction and taste: what the work is for, what's in and out, what callers see, how much risk to accept, and choices of style. Put only those to the user. Technical design is yours to settle and report, as the implementation approach in step 5, and so is fixing a defect in a draft of the brief's agreed wording, by the defect tests in `domain-modeling`.

Every option you put to the user says what it costs (size, new dependencies, permissions) and whether it can be undone.

## Steps

### 1. Value

Before any design, ask one question, alone: is this needed, already delivered, covered elsewhere, or already rejected? First run the checks that answer it, and report where you looked:

- **Delivered or covered:** search the codebase for the behaviour by domain concept, not just the issue's wording, and the tracker for open and closed issues that overlap it.
- **Rejected:** negative ADRs, in the repository and in open issues, and earlier rejections found as `issue-tracker` describes.

Give your own view with the evidence. If your checks doubted the work, say why before recommending it. If the user says it isn't needed, propose the closing comment `issue-tracker` describes, close the issue once they confirm, and stop.

Done when the user has said the work is needed, or the issue is closed.

### 2. Environment facts

Establish the facts the design depends on. Start from this list, which isn't closed:

- the credentials involved, and the permissions they actually hold;
- release status;
- organisational restrictions, such as blocked package registries or allowed CI actions;
- other agents working in the checkout;
- where configuration and fixtures live.

Read the project's instructions first, look up the rest yourself, and ask the user only for what you can't find. A stable fact you had to find, such as where configuration lives, release status, a restriction, or the permission boundary a credential is meant to have, is proposed as a project-instruction line (see Recording). A changing fact, such as the permissions a credential holds now or other agents in the checkout, is looked up every time.

Done when every fact the design depends on is known.

### 3. Intent and scope

Grill the user on intent, scope, direction and taste, a round at a time, sharpening domain terms as decisions land.

- **Open-ended investigation:** ask about a budget for looking things up: what effort is in proportion, and when to stop. When it's spent, report what you know and ask whether to go on. Other work has no budget.
- **Bug:** confirm the reproduction from the reporter's steps with existing commands, and report it as confirmed (with the code path), failed, or short of detail. Then settle the intended behaviour. Diagnosis needed to decide is a spike.

Done when `grilling`'s frontier for intent and scope is empty.

### 4. Split check

Split the issue if it holds more than one vertical slice, or if the implementation approach shows it won't fit one session. Draft the slices as **tracer bullets**:

<vertical-slice-rules>

- Each slice cuts a narrow but COMPLETE path through every layer (schema, API, UI, tests): vertical, NOT a horizontal slice of one layer
- A completed slice is demoable or verifiable on its own
- Each slice is sized to fit in a single fresh context window
- Any prefactoring should be done first, as a slice of its own

</vertical-slice-rules>

Give each slice its **blocking edges**: the other slices that must complete before it can start.

**Wide refactors are the exception to vertical slicing.** A **wide refactor** is one mechanical change (rename a column, retype a shared symbol) whose **blast radius** fans across the whole codebase, so a single edit breaks thousands of call sites at once and no vertical slice can land green. Don't force it into a tracer bullet; sequence it as **expand–contract**. First expand: add the new form beside the old so nothing breaks. Then migrate the call sites over in batches sized by blast radius (per package, per directory), each batch its own slice blocked by the expand, keeping CI green batch to batch because the old form still exists. Finally contract: delete the old form once no caller remains, in a slice blocked by every migrate batch. When even the batches can't stay green alone, keep the sequence but let them share an integration branch that all block a final integrate-and-verify slice; green is promised only there.

Present the breakdown as a numbered list, each slice with its title, what blocks it, and the end-to-end behaviour it makes work. Ask whether the granularity is right, whether each blocking edge genuinely gates its slice, and whether any slices should merge or split. Iterate until the user approves it.

Then the original becomes a parent: rewrite its body as a brief holding the shared value and intent, with its children listed. Open each slice as a child issue, blockers first, with blocked-by links and the parent link (`issue-tracker`). Its body states what it delivers, and carries the glossary terms, ADRs and project-instruction lines whose change it holds. Each child gets its own design phase when it's taken: aligning it then starts at step 2, taking value and intent from the parent. A parent gets a category but no ready label, and alignment of the parent ends here.

Done when the issue is one slice, or the user has approved the split and every child is open with its links.

### 5. Implementation approach

Design the **implementation approach**: the overall implementation, or two or three designed independently (`codebase-design`'s design-it-twice pattern), at a grain the user can decide on: whole approaches, never "a list or a stack". For each, give its trade-offs and compromises, its cost and reversibility, any departure from what alignment agreed, and the seams it will be tested at. Say which you recommend and why. For a Bug, the approach may be "diagnose with `diagnosing-bugs`, then fix behind a regression test". If the approach won't fit one session, go back to step 4.

**Adversarial pass.** Give a sub-agent with a fresh context only the approach, the issue and the repository. It checks the approach against documented contracts, ADRs (negative ones included, and those in open issues), the project's instructions and the environment facts, and looks for a cheaper option that meets the intent and for anything that contradicts what alignment agreed. It also loads `domain-modeling` and checks each draft of the brief's **agreed wording**, the text the brief will give word for word, against the defect tests `domain-modeling` gives. Without sub-agents, make the pass yourself and say so. It runs on every approach, and on a small issue it's a small pass. Revise the approach for what you can resolve, and fix each defect it finds in a draft. A finding on a draft that isn't a defect is the user's to decide. Its findings inform the user rather than debate you.

Record the approach and the pass's findings as a comment on the issue, listing each fix to a draft with its old text, new text and the test it fails. Ask the user to sign it off only when at least one of these holds:

- there's more than one viable approach;
- a one-way door: permissions or consent, a public contract after release, destructive writes, a new dependency;
- it departs from what alignment agreed, which a fix to a defect in a draft doesn't;
- its cost is out of proportion to the intent;
- the adversarial pass found something you couldn't resolve.

Otherwise go ahead, and report the approach in one line.

Done when the approach is recorded, and signed off wherever the list applies.

### 6. The brief

Rewrite the issue's body in place as the brief. The tracker's edit history keeps what was first asked, and comments hold the evidence and discussion.

```markdown
## Problem

What's wrong or missing now, from the perspective of the person using the project.

## Decision

What will be delivered, and the implementation approach. One line for each fine-grained choice a reviewer might question, saying whether it can be reversed.

## Acceptance

- [ ] Criterion 1, testable on its own
- [ ] A criterion for writing each entry in Domain notes

## Out of scope

- Something that won't be changed or addressed here
- An adjacent feature that might seem related but is separate

## Domain notes

### Glossary
### ADR <number>
### Project instructions
```

Write it to these principles:

- **Durability over precision.** The issue may wait days or weeks while the codebase changes. Describe interfaces, types and behavioural contracts, and name the types, function signatures or config shapes to look for. Leave out file paths and line numbers, which go stale, and don't assume the current structure will stay. Exception: if a spike produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it and note briefly that it came from a spike. Trim it to the decision-rich parts.
- **Behaviour, not procedure.** Say what the system should do, not how to implement it: "The `SkillConfig` type accepts an optional `schedule` field of type `CronExpression`", not "Open src/types/skill.ts and add a field on line 42".
- **Criteria that can each be tested.** The implementing agent needs to know when it's done. Every criterion is concrete and can be verified on its own.
- **Explicit scope.** The out-of-scope section keeps the agent from gold-plating or assuming adjacent work.

Check the agreed wording in the Decision and Acceptance against the defect tests in `domain-modeling`, and fix each defect: the adversarial pass ran before they were written.

Done when the body is the brief and nothing it relies on is only in a comment.

### 7. Category and the ready label

Set the issue's category and apply the ready label, as `issue-tracker` describes.

Done when the issue carries both.

## Recording

Record each glossary term, ADR and project-instruction line in the issue's Domain notes as soon as it settles, in the formats `domain-modeling` gives.

Propose a project-instruction line only if the agent would get it wrong without it. A changed rule replaces its line rather than adding another. When a rule looks true in every project, such as "generate your own test fixtures rather than asking", say so and suggest an almanac issue for a user-level instruction; meanwhile record it as a project line.

**Reach check.** Whenever you record an entry that spans issues (an ADR, a negative one included, or a project-instruction line), list the delivered and aligned issues it touches. Then propose one of these for the user's approval: fold the change into the current work, amend the briefs of aligned issues not yet built, or open one retrofit issue.

## Done

Alignment is done when:

- the body is a brief of about a page;
- each acceptance criterion can be checked on its own;
- every settled glossary term, ADR and project-instruction line is in Domain notes;
- every open question is answered, or deferred to a named issue.

Tell the user the issue is ready. The go-ahead to implement it is separate.
