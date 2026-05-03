---
name: review
description: Multi-dimension code review (design, accessibility, performance, security) for an Expo React Native project. Use after writing or changing UI/feature code, before opening a PR, or when the user asks for a review. Optionally takes a file/dir path.
---

# /review

> Multi-dimension code review: design, accessibility, performance, and security in one pass.

## Input

No argument needed. Reviews the current project state.
Optionally: `/review ./src/app/(tabs)/index.tsx` to review a specific file or directory.

## Output

Inline findings + summary report printed to console.

## Workflow

1. Determine scope: specific file/dir (if argument) or full `src/` (if no argument)
2. Run all 4 review dimensions in parallel
3. Present findings grouped by dimension with severity levels
4. Propose fixes for critical/high issues

## Review Dimensions

### 1. Design Consistency

Check against `docs/DESIGN.md` (if exists) and `tailwind.config.js`:

- **Token usage**: Are colors/spacing from design tokens or hardcoded values?
- **NativeWind compliance**: Any `StyleSheet.create()` usage? (should be className only)
- **Component consistency**: Do similar UI elements use the same component/classes?
- **Spacing rhythm**: Is spacing consistent (using the defined scale)?
- **Typography**: Are text styles using the defined size scale?
- **Dark mode**: Do all screens respect dark mode CSS variables?
- **Empty states**: Does every list/data view have an empty state?
- **Loading states**: Does every async view have a loading state?

### 2. Accessibility (a11y)

- **Touch targets**: All pressable elements >= 44x44px (Apple HIG minimum)
- **accessibilityLabel**: All interactive elements have labels
- **accessibilityRole**: Buttons have `role="button"`, links have `role="link"`, etc.
- **Color contrast**: Text meets WCAG AA (4.5:1 for body, 3:1 for large text)
- **Screen reader flow**: Logical reading order (no confusing layout jumps)
- **accessibilityHint**: Complex actions have hints
- **Reduced motion**: Animations respect `useReducedMotion()` from Reanimated
- **Dynamic type**: Text scales with system font size (no fixed px that ignores scaling)

### 3. Performance

- **Re-renders**: Components using inline functions/objects in props (causes unnecessary re-renders)
- **List optimization**: Large lists using FlashList (not FlatList)? `keyExtractor` defined?
- **Image optimization**: Using `expo-image` (not RN Image)? Proper `contentFit`?
- **Bundle concerns**: Large imports that could be lazy-loaded?
- **Memoization**: Expensive computations wrapped in `useMemo`? Stable callbacks with `useCallback`?
- **Query optimization**: TanStack Query `staleTime` appropriate? No waterfall queries?
- **Animation thread**: Animations using Reanimated (UI thread) not Animated (JS thread)?
- **Memory leaks**: Subscriptions/intervals cleaned up in `useEffect` return?

### 4. Security

- **Secrets exposure**: Any API keys, tokens, or secrets hardcoded? (should use env.ts)
- **Input validation**: User inputs validated before sending to API?
- **Deep link injection**: Expo Router params sanitized?
- **Secure storage**: Sensitive data using `expo-secure-store` (not AsyncStorage)?
- **Auth state**: Protected routes checking auth before rendering?
- **SQL injection**: Supabase queries using parameterized inputs (not string concat)?
- **XSS in WebView**: If WebView used, is content sanitized?
- **HTTPS only**: All API calls using HTTPS?

## Severity Levels

| Level    | Meaning                              | Action                      |
| -------- | ------------------------------------ | --------------------------- |
| CRITICAL | Security vulnerability or crash risk | Must fix before shipping    |
| HIGH     | Performance issue or a11y violation  | Fix before App Store review |
| MEDIUM   | Design inconsistency or minor issue  | Fix when convenient         |
| LOW      | Suggestion or best practice          | Nice to have                |

## Output Format

```
## Review Summary

| Dimension | Critical | High | Medium | Low |
|-----------|----------|------|--------|-----|
| Design    | 0        | 2    | 5      | 1   |
| A11y      | 1        | 3    | 2      | 0   |
| Perf      | 0        | 1    | 3      | 2   |
| Security  | 0        | 0    | 1      | 0   |

## Critical & High Issues

### [CRITICAL] [a11y] src/components/ui/button.tsx:15
Missing accessibilityLabel on primary button.
**Fix**: Add `accessibilityLabel={label}` prop.

### [HIGH] [perf] src/app/(tabs)/index.tsx:42
Inline function in FlatList renderItem causes re-renders every render cycle.
**Fix**: Extract to `useCallback` or component-level function.

### [HIGH] [design] src/app/(tabs)/profile.tsx:8
Hardcoded color `#333` instead of design token `text-text`.

...

## Medium & Low Issues
(grouped by file)
```

## Rules

- Read `docs/DESIGN.md` and `tailwind.config.js` before reviewing design consistency
- Always check the FULL file, not just the first few lines
- Group findings by file when listing medium/low issues
- For critical/high issues, always propose a concrete fix
- Don't flag issues in generated/config files (node_modules, .expo, etc.)
- Don't flag intentional deviations documented in CLAUDE.md
- If reviewing a single file, still check its imports and dependencies for issues
