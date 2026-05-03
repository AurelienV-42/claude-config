---
description: Write a focused technical spec (architecture, data model, API, edge cases, plan) for a feature — derived from a product spec when available.
---

# /my-spec-tech

> Technical spec — architecture and implementation plan, paired with a product spec.

## Input

Argument: path to the product spec (e.g., `/my-spec-tech ./docs/specs/product/my-feature.md`).
If no argument, ask which feature and create one without product spec link.

## Output

`docs/specs/tech/<slug>.md` — mirror the product spec slug when possible.

## Workflow

1. Read the product spec (if provided).
2. Read project context: `package.json`, `CLAUDE.md`, key folders (`src/types`, `src/services`, etc.).
3. **Fetch current API docs via Context7** for any library you'll touch — don't trust stale knowledge.
4. Propose answers for each section. Ask only when there's a real architectural fork.
5. Write the spec.

## Spec Structure

```markdown
# [Feature Name] — Tech Spec

**Product spec**: [link to ./docs/specs/product/<slug>.md]

## Context

One paragraph: what we're building, in technical terms. Skip if redundant with product spec.

## Architecture

ASCII diagram of components and how they connect. Show the layers: UI → service → store → DB/API.

\`\`\`
[Component A] ──> [Service B] ──> [API/DB]
                       │
                       └─> [Store / Cache]
\`\`\`

## Data Model

New or changed types, tables, schemas. Use TS interfaces or SQL — whichever is closer to the implementation.

\`\`\`typescript
interface Foo {
  id: string;
  ...
}
\`\`\`

## API / Contracts

Endpoints, RPCs, mutations, queries. Include shape and auth requirements.

| Method | Path / Function | Input | Output | Auth |
| ------ | --------------- | ----- | ------ | ---- |
| ...    | ...             | ...   | ...    | ...  |

## Dependencies

Libraries to add, with justification. Note bundle impact for RN / mobile.

| Lib | Why | Bundle impact |
| --- | --- | ------------- |
| ... | ... | ...           |

## Edge Cases & Failure Modes

- Network down — what happens?
- Empty / loading / error states for every UI surface
- Race conditions (concurrent writes, stale state, etc.)
- Permissions denied
- Backwards compat with existing data

## Implementation Plan

Ordered steps. Each step is independently shippable when possible.

1. ...
2. ...
3. ...

## Testing Strategy

What to test and how. Unit / integration / manual / E2E.

- Unit: ...
- Integration: ...
- Manual / device check: ...

## Rollout

- Behind feature flag? Yes / no. If yes, flag name.
- Migration steps (DB, env vars, config).
- Rollback plan if it goes wrong.

## Open Questions

- **TODO**: ...
```

## Rules

- Always link the product spec when one exists
- Use Context7 for current library APIs — never trust LLM memory for SDK details
- Architecture diagram is mandatory, even if simple — it forces clarity
- Edge cases section is mandatory — it's the #1 source of bugs found in review
- Implementation plan must have ordered steps — "everything at once" = unscoped
- Bundle impact matters for RN; note it for any new dep > 50kb
- Mark every uncertainty as **TODO** so it surfaces in review
- File naming: `kebab-case-feature-name.md` (mirror product spec slug)
