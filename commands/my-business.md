---
description: Define the business foundation (vision, audience, features, screens, monetization) for an Expo React Native app — outputs docs/BUSINESS.md.
---

# /my-business

> Define the business foundation for an Expo React Native app.

## Input

Argument: path to a business idea/spec file (e.g., `/my-business ./idea.md`)

## Output

`docs/BUSINESS.md` in the current project root.

## Workflow

1. Read the business spec file provided as argument
2. Research the domain using web search: competitors, market trends, similar apps, App Store ratings
3. Where the spec is vague, **propose answers with reasoning** rather than just asking
4. Ask clarifying questions in batches (skip what's already clear from the spec)

## Question Batches

### Batch 1: Vision & Market

- **Target audience**: Propose based on spec + research. Who exactly uses this?
- **Core problem**: Confirm the #1 pain point this solves
- **Competitor analysis**: Research and present findings — app names, ratings, download estimates, feature gaps, pricing
- **Monetization model**: Propose free/freemium/paid/subscription with reasoning based on competitors and domain

### Batch 2: MVP & Features

- **P0 features** (must-have for launch) vs **P1** (v1.1) vs **P2** (later) — propose split
- **Primary user flow**: The core action loop (what users do every session)
- **Secondary flows**: Other important but less frequent actions
- **Onboarding needs**: What does the user need to understand before using the app?

### Batch 3: Screens & Navigation

- **Navigation structure**: Tabs + names + lucide icon names
- **Full screen inventory**: Propose all screens (including auth, onboarding, settings, modals)
- **Modal flows**: Which actions use bottom sheets or modals?
- **Settings page contents**: What settings are needed?

### Batch 4: Data & Content

- **Core data entities**: Fields, types, required/optional — propose from spec
- **Entity relationships**: How entities connect (1:N, N:N, ownership)
- **User-generated content**: What does the user create/edit?
- **Data display patterns**: Lists, cards, charts, calendar views?

### Batch 5: Edge Cases & Growth

- **Offline behavior**: What works offline? What requires connection?
- **Push notification triggers**: Which events notify the user?
- **Social/sharing features**: Any sharing, export, or social elements?
- **Import/export needs**: Data portability requirements?

## Output Format

Write `docs/BUSINESS.md` with this exact structure:

```markdown
# [App Name]

## Tagline

One-line description.

## Problem Statement

What problem this solves and why existing solutions fall short.

## Target Audience

Who uses this, their demographics, behavior patterns.

## Competitor Analysis

| App | Rating | Pricing | Strengths | Weaknesses |
| --- | ------ | ------- | --------- | ---------- |
| ... | ...    | ...     | ...       | ...        |

Key gaps in the market: ...

## Feature List

### P0 (MVP)

- Feature 1: description
- Feature 2: description

### P1 (v1.1)

- Feature: description

### P2 (Future)

- Feature: description

## Screen Map

List every screen with a short description.

## Navigation Structure

- Tab 1: [Name] (lucide icon: icon-name) — purpose
- Tab 2: [Name] (lucide icon: icon-name) — purpose
- ...

## Data Model

### [Entity Name]

| Field | Type | Required | Notes |
| ----- | ---- | -------- | ----- |
| ...   | ...  | ...      | ...   |

Relationships: ...

## User Flows

### [Flow Name]

1. Step 1
2. Step 2
3. ...

## Monetization

Free tier: ...
Premium tier: ...
Pricing: ...

## Settings

- Setting 1: description
- Setting 2: description

## Edge Cases

### Offline Behavior

### Empty States

### Error Handling

### Push Notifications
```

## Rules

- Be opinionated — propose concrete answers, don't leave blanks
- Every screen mentioned must have a clear purpose
- Data model must be specific enough to generate DB tables
- Feature priorities must be ruthlessly honest (P0 = absolute minimum)
- Monetization must be realistic for the domain
- Use web search extensively for competitor research
