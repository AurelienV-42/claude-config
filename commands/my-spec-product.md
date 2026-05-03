---
description: Write a focused product spec (problem, users, user stories, scope, success metrics) for a feature or epic — short but structured.
---

# /my-spec-product

> Product spec — short, structured, opinionated.

## Input

Free-form description of the feature/epic, or a path to an idea doc.

## Output

`docs/specs/product/<slug>.md` — one file per spec.

## Workflow

1. Parse the input (text or file).
2. If the project has `docs/BUSINESS.md`, read it for context.
3. For each missing section, propose a concrete answer based on context. Ask the user only when ambiguity is real.
4. Write the spec.

## Spec Structure

```markdown
# [Feature Name]

## Problem

Who is suffering from what, today. One paragraph max. Be specific about the pain — vague problems produce vague specs.

## Users

The 1-2 personas this is for. One sentence each. Skip if obvious from BUSINESS.md.

## User Stories

3-7 stories in the format: **As a [user], I want [action], so that [outcome]**. Ordered by priority.

- As a ..., I want ..., so that ...
- ...

## Scope

### In

- What this spec covers (be concrete — exact screens / actions / states)

### Out (non-goals)

- What this spec explicitly does NOT cover. Listing non-goals prevents scope creep.

## Success Metrics

How we'll know it works. Pick 1-3 measurable signals:

- Activation: % of users who use the feature within X days of launch
- Engagement: median uses per active user per week
- Outcome: business metric this should move (retention, conversion, etc.)

## Risks & Open Questions

- **Risk**: ...
- **Open question**: ... (mark as **TODO**: needs decision before implementation)
```

## Rules

- Be opinionated — propose answers, don't leave blanks
- User stories must be testable, not abstract ("I want a better experience" is not a story)
- Non-goals are mandatory — spec without non-goals = unscoped spec
- Success metrics must be measurable. "Users like it" is not a metric.
- Max 1 page when printed. If it overflows, split into multiple specs.
- File naming: `kebab-case-feature-name.md`
- If a `docs/BUSINESS.md` exists, link to it in the spec ("See BUSINESS.md § Feature List")
- Open questions are OK — flag them clearly as TODO so they're not forgotten
