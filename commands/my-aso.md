---
description: Generate App Store Optimization content (title, subtitle, keywords, description, screenshots) for an Expo React Native app — outputs docs/ASO.md.
---

# /my-aso

> Generate App Store Optimization content for an Expo React Native app.

## Input

No argument needed. Reads from the current project:

- `docs/BUSINESS.md` (required)
- `docs/DESIGN.md` (optional)
- `CLAUDE.md` (optional)
- `package.json` (optional)
- `app.config.ts` (optional)

## Output

`docs/ASO.md` in the current project root.

## Workflow

1. Read all available project docs (BUSINESS.md, DESIGN.md, app.config.ts, package.json)
2. Research competitors' App Store listings using web search
3. Analyze competitor keywords, titles, subtitle strategies, descriptions
4. Generate optimized ASO content
5. Ask questions if needed

## Question Batches

### Batch 1: ASO Strategy

- **Primary market**: Which country/region to optimize for first? (France, US, global?)
- **Tone of voice**: Professional, casual, exciting, trustworthy, playful?
- **Key differentiator**: What's the #1 thing to highlight vs competitors?
- **Screenshots priority**: Which 3 screens tell the best story?

## Output Format

Write `docs/ASO.md` with this exact structure:

```markdown
# App Store Optimization

## Competitor Analysis

### [Competitor 1]

- **Title**: Their App Store title
- **Subtitle**: Their subtitle
- **Rating**: X.X (N ratings)
- **Keyword strategy**: Observed keywords in title/subtitle/description
- **Strengths**: What they do well in their listing
- **Weaknesses**: Gaps we can exploit

### [Competitor 2]

(repeat for 3-5 competitors)

## App Store Listing (English)

### Title (30 chars max)

`[Title]` (X chars)

### Subtitle (30 chars max)

`[Subtitle]` (X chars)

### Keywords (100 chars, comma-separated)

`keyword1,keyword2,keyword3,...` (X chars)

### Category

Primary: [Category]
Secondary: [Category]

### Promotional Text (170 chars)

> [Text] (X chars)

_Update this for seasonal events, new features, promotions._

### Description (4000 chars max)

[Full formatted description with:

- Opening hook (first 3 lines visible before "more")
- Feature bullets with emojis
- Social proof section
- Call to action
- Version highlights]

(X chars)

## App Store Listing (French)

### Title (30 chars max)

`[Title]` (X chars)

### Subtitle (30 chars max)

`[Subtitle]` (X chars)

### Keywords (100 chars, comma-separated)

`keyword1,keyword2,keyword3,...` (X chars)

### Promotional Text (170 chars)

> [Text] (X chars)

### Description (4000 chars max)

[Full French description, culturally adapted — not a direct translation]

(X chars)

## Keyword Strategy

### Primary Keywords (high volume, medium competition)

| Keyword | Est. Volume | Competition | In Title/Subtitle? |
| ------- | ----------- | ----------- | ------------------ |
| ...     | ...         | ...         | ...                |

### Secondary Keywords (medium volume, low competition)

| Keyword | Est. Volume | Competition | Rationale |
| ------- | ----------- | ----------- | --------- |
| ...     | ...         | ...         | ...       |

### Long-tail Keywords

- [keyword phrase]: why it's valuable
- ...

### Keyword Tier Matrix

| Keyword | Tier | Placement     | Volume | Competition |
| ------- | ---- | ------------- | ------ | ----------- |
| ...     | T1   | Title         | High   | ...         |
| ...     | T2   | Subtitle      | Med    | ...         |
| ...     | T3   | Keyword field | Med    | ...         |

_T1 = Title (highest weight), T2 = Subtitle, T3 = Keyword field only._
_Never duplicate T1/T2 words in T3 — Apple ignores duplicates._

### Keywords to Avoid

- [keyword]: reason "too competitive / irrelevant / wrong audience"
- ...

## Screenshot Strategy

### The First Three Rule

The first 3 screenshots are visible without scrolling — they must tell a complete story:

1. **Hero shot**: Primary value prop — what the app IS
2. **Core action**: The main thing users DO every session
3. **Differentiator**: What makes this app UNIQUE vs competitors

### Full Screenshot Order (10 max)

| Position | Screen           | Caption     | Purpose             |
| -------- | ---------------- | ----------- | ------------------- |
| 1        | [Hero]           | "[Caption]" | Value prop          |
| 2        | [Core action]    | "[Caption]" | Daily use           |
| 3        | [Differentiator] | "[Caption]" | Unique feature      |
| 4-10     | ...              | ...         | Supporting features |

### Caption Text (EN)

1. "[Caption 1]" — benefit-focused, not feature-focused
2. "[Caption 2]"
3. "[Caption 3]"
4. "[Caption 4]"
5. "[Caption 5]"

### Caption Text (FR)

1. "[Caption 1]"
2. "[Caption 2]"
3. "[Caption 3]"
4. "[Caption 4]"
5. "[Caption 5]"

## iOS Cross-Localization Strategy

Add secondary locales in App Store Connect to expand keyword capacity:

- Each locale gets its own 100-char keyword field
- Add locales where your audience exists even if you don't translate the full app
- Example: add Spanish (Mexico) + Portuguese (Brazil) + German for extra keyword slots
- Keywords in secondary locales still contribute to search ranking in primary market

Recommended secondary locales: [propose based on target market]

## Localization Notes

### Cultural Adaptations

- **France**: [specific notes on tone, keyword preferences, cultural references]
- **US**: [specific notes]

### Key Differences by Language

- Keywords that work in EN but not FR (and vice versa)
- Features to emphasize differently per market

## 30-Day ASO Kickstart Plan

### Week 1: Foundation

- [ ] Finalize title, subtitle, keywords for primary market
- [ ] Write and polish descriptions (EN + FR)
- [ ] Design first 5 screenshots with captions

### Week 2: Expand

- [ ] Add secondary locale keywords
- [ ] Create remaining screenshots (6-10)
- [ ] Set up ASO tracking (AppFollow, AppTweak, or manual spreadsheet)

### Week 3: Soft Launch

- [ ] Submit to App Store
- [ ] Monitor initial keyword rankings
- [ ] Collect first reviews (prompt via in-app review API)

### Week 4: Optimize

- [ ] Analyze keyword ranking data
- [ ] A/B test screenshot order (if using App Store Connect experiments)
- [ ] Adjust keywords based on actual search volume data
- [ ] Update promotional text for current positioning

## Measurement Cadence

| Frequency | Action                                                     |
| --------- | ---------------------------------------------------------- |
| Weekly    | Check keyword rankings, download trends                    |
| Monthly   | Review conversion rate, update promotional text            |
| Quarterly | Full ASO audit: keywords, screenshots, description refresh |

## A/B Testing Recommendations

- **App Store Connect Product Page Optimization**: Test up to 3 treatments
- Test one variable at a time: screenshots OR description OR icon
- Run tests for minimum 7 days, ideally 14
- Recommended first test: screenshot order (biggest conversion impact)
```

## Rules

- Always include character counts next to titles/subtitles/keywords to verify limits
- Keywords must NOT duplicate words already in title or subtitle (Apple ignores duplicates)
- French content must be culturally adapted, not literal translation
- Research real competitor listings via web search — don't fabricate data
- Description first 3 lines are critical — they show before the "more" button
- Propose specific screenshot captions that highlight benefits, not features
- Use the keyword tier matrix (T1/T2/T3) to show placement strategy
- Apply the First Three Rule for screenshot ordering
