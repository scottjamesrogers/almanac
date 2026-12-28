---
name: domain-modeling
description: Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR.
---

# Domain Modeling

Actively build and sharpen the project's domain model as you design. This is the *active* discipline: challenging terms, inventing edge-case scenarios, and writing the glossary and decisions down the moment they crystallise. (Merely *reading* `GLOSSARY.md` for vocabulary is not this skill: that's a one-line habit any skill can do. This skill is for when you're changing the model, not just consuming it.)

## File structure

Most repos have a single [bounded context](https://martinfowler.com/bliki/BoundedContext.html), in the DDD sense:

```
/
├── GLOSSARY.md
├── docs/
│   └── adr/
│       ├── 0001-event-sourced-orders.md
│       └── 0002-postgres-for-write-model.md
└── src/
```

If a `GLOSSARY-MAP.md` exists at the root, the repo has multiple contexts. The map points to where each one lives:

```
/
├── GLOSSARY-MAP.md
├── docs/
│   └── adr/                          ← system-wide decisions
├── src/
│   ├── ordering/
│   │   ├── GLOSSARY.md
│   │   └── docs/adr/                 ← context-specific decisions
│   └── billing/
│       ├── GLOSSARY.md
│       └── docs/adr/
```

Record each glossary term and ADR where the current phase writes. While aligning (agreeing what an issue will deliver before it is implemented), add it in the same format to the issue the alignment skill names, or else the issue being aligned; it reaches these files when that issue is implemented. While implementing, write it to `GLOSSARY.md` and `docs/adr/`.

A line meant for the project's instructions is recorded the same way. While aligning, add it word for word under a `### Project instructions` subsection of the issue's Domain notes, naming the file and section it goes into. While implementing, write it to that file and section.

While implementing, create files lazily: only when you have something to write. If no `GLOSSARY.md` exists, create one when the first term is resolved. If no `docs/adr/` exists, create it when the first ADR is needed.

## During the session

### Challenge against the glossary

When the user uses a term that conflicts with the existing language in `GLOSSARY.md`, call it out immediately. "Your glossary defines 'cancellation' as X, but you seem to mean Y. Which is it?"

### Sharpen fuzzy language

When the user uses vague or overloaded terms, propose a precise canonical term. "You're saying 'account': do you mean the Customer or the User? Those are different things."

### Qualify generic nouns

When a generic noun (action, event, status, type) would mean two things in one context, **qualify** it with the concept that owns it: **Message Action**, not **Action**. Across contexts, leave it bare: the context already **qualifies** it.

### Discuss concrete scenarios

When domain relationships are being discussed, stress-test them with specific scenarios. Invent scenarios that probe edge cases and force the user to be precise about the boundaries between concepts.

### Cross-reference with code

When the user states how something works, check whether the code agrees. If you find a contradiction, surface it: "Your code cancels entire Orders, but you just said partial cancellation is possible. Which is right?"

### Check for defects

Check each record (a glossary term, ADR or project-instruction line) as you draft it, and any agreed wording (the text an issue's brief gives word for word), against these tests. It has a defect if it:

1. **Untrue**: states something untrue of the repository;
2. **Contradiction**: contradicts the glossary or another record;
3. **Undefined term**: uses a domain term the glossary or repository doesn't define, or defines differently;
4. **Format**: breaks its record's format;
5. **Ambiguous**: doesn't parse, or can be read two ways;
6. **Convention**: breaks a convention the text around it follows.

Length is a defect only where the record's format sets a count, such as a glossary definition's "One or two sentences max". A finding that fails no test isn't a defect: it's a choice, already made or still open, or taste. Name a defect by its test's label. Fix a defect in a draft as you record it.

### Record terms inline

When a term is resolved, record it right there, where the current phase writes. Don't batch these up: capture them as they happen. Use the format in [GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md).

`GLOSSARY.md` should be totally devoid of implementation details. Do not treat `GLOSSARY.md` as a spec, a scratch pad, or a repository for implementation decisions. It is a glossary and nothing else.

### Offer ADRs sparingly

Only offer to create an ADR when all three are true:

1. **Hard to reverse**: the cost of changing your mind later is meaningful
2. **Surprising without context**: a future reader will wonder "why did they do it this way?"
3. **The result of a real trade-off**: there were genuine alternatives and you picked one for specific reasons

If any of the three is missing, skip the ADR. For a decision not to do something, read 'hard to reverse' as 'likely to be proposed again'. Use the format in [ADR-FORMAT.md](./ADR-FORMAT.md).
