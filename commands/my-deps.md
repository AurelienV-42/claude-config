---
description: Audit dependencies in an Expo / React Native project — runs expo-doctor, finds outdated/abandoned libs, proposes modern replacements (mmkv over async-storage, true-sheet over gorhom, Temporal over Moment, etc.).
---

# /my-deps

> Dependency audit for an Expo / React Native project.

## Input

No argument needed. Audits the current project.

Optional: `--no-web` to skip the web research pass (faster, but misses recent deprecations).

## Output

A grouped report printed to console:

- **expo-doctor findings** — version mismatches, RN compat issues
- **Outdated** — packages with newer versions available
- **Aging / deprecated** — libs that still work but should be replaced
- **Suggested replacements** — modern alternatives with rationale
- **Unused** — packages in `package.json` not imported anywhere
- **Action plan** — ordered, copy-pasteable commands

## Workflow

### 1. Pre-flight

```bash
# Confirm we're in an Expo / RN project
test -f package.json
grep -E '"(expo|react-native)"' package.json
```

If not Expo/RN, abort and recommend a generic dep audit instead.

### 2. Run Expo Doctor

```bash
npx expo-doctor@latest
```

Capture the full output. Don't fix anything yet — just collect findings.

### 3. Native dependency check

```bash
# Outdated packages
npm outdated --json 2>/dev/null || true

# Abandoned / unused detection
npx depcheck --json 2>/dev/null || echo "depcheck not available"
```

### 4. Web research (unless --no-web)

For each suspicious library detected (or for the full top of `dependencies`), search the web for:

- "<lib> deprecated" / "<lib> abandoned"
- "<lib> alternative 2026"
- "<lib> vs <known-modern-alternative>"

Use this to populate the **aging / deprecated** section. Don't fabricate — only flag if there's real public signal (deprecation notice, archived repo, dead maintainers).

### 5. Apply known replacement rules

These are common Expo/RN replacements as of 2026 — flag any that apply to this project:

| Old / aging                   | Modern replacement              | Why |
| ----------------------------- | ------------------------------- | --- |
| `@react-native-async-storage/async-storage` | `react-native-mmkv` | Sync, ~30× faster, encryption support, no native bridge cost |
| `@gorhom/bottom-sheet`        | `react-native-true-sheet`       | Native iOS sheet, better gesture handling, no JS thread blocking |
| `react-native-fast-image`     | `expo-image`                    | First-party Expo, better caching, supports SVG/animated formats |
| `moment`                      | `temporal-polyfill` (complex date logic) or `date-fns` (formatting) | Moment is deprecated. Temporal for tz/duration math; date-fns for simple formatting |
| `dayjs`                       | `temporal-polyfill` if logic-heavy, else keep | Dayjs OK for formatting; Temporal wins when you do date arithmetic |
| `lodash`                      | Native ES + targeted deps       | Lodash is overkill in 2026 — most features are native or replaceable with 1-line helpers |
| `react-native-toast-message`  | `sonner-native`                 | Better DX, more polish |
| `redux` / `redux-toolkit` (UI state) | `zustand`               | Smaller, simpler for client state. Keep RTK if you actually need devtools / time-travel |
| `axios` (RN-only projects)    | `fetch` + `tanstack-query`      | Smaller bundle; tanstack handles retries/caching natively |
| `react-native-vector-icons`   | `@expo/vector-icons` (Expo) or `lucide-react-native` | Better tree-shaking, simpler setup |
| `react-native-flash-message`  | `sonner-native`                 | Same reasoning as toast-message |
| `react-native-modal`          | `react-native-true-sheet` (sheets) or built-in `Modal` | TrueSheet for partial overlays, RN built-in for full-screen |
| `react-native-config`         | `expo-constants` + `expo-build-properties` | First-party Expo, no native build step |
| `formik`                      | `react-hook-form` (+ `zod`)    | Smaller, less re-render churn, better TS |
| `yup`                         | `zod`                           | TS-first, faster, smaller |
| `crypto-js`                   | `expo-crypto` or native Web Crypto | Native, smaller, faster |
| `@react-navigation/*` only    | Consider `expo-router`          | File-based routing, deep links built-in. Keep RN-Nav if you have heavy custom transitions |

Always justify per-project — don't blindly apply. e.g., keep `lodash` if it's used heavily and tree-shaken; replace `gorhom-bottom-sheet` only if the project doesn't depend on Reanimated layout APIs unique to it.

### 6. Temporal vs date-fns rule (per project memory)

If date handling is detected:

- **Temporal** wins when: timezones, durations, calendar arithmetic, recurring events
- **date-fns** wins when: simple formatting, "X days ago" displays, single-use cases
- Note bundle: temporal-polyfill ≈ 30kb gz, date-fns ≈ 8-15kb depending on imports

Ask the user which path before recommending — don't assume.

### 7. Find unused dependencies

```bash
npx depcheck
```

List declared deps with no imports. Cross-check manually for false positives (Babel plugins, dynamic imports, peer-only).

### 8. Compose the report

```
## Dependency Audit

### expo-doctor
[verbatim findings, grouped]

### Outdated (npm outdated)
| Package | Current | Latest | Type |
| ------- | ------- | ------ | ---- |
| ...     | 1.2.3   | 2.0.0  | major |

### Aging / Deprecated
- **<lib>**: <reason> → suggest **<replacement>** (<why>)
- ...

### Unused
- <lib>: not imported anywhere — safe to remove?

### Action Plan
1. \`npx expo install --fix\` — align all Expo deps with SDK
2. \`npm uninstall lib-old && npm install lib-new\` — replacement
3. ... (each step a single, runnable command)

### Notes
- Bundle impact summary (before / after estimates if known)
- Any breaking-change call-outs to watch for
```

## Rules

- **Don't auto-fix anything** — produce a report and an action plan only
- **Never blindly apply replacement rules** — confirm per-project relevance
- **Always run `expo-doctor` first** — its findings supersede generic npm audits in Expo projects
- **Web research must be real** — quote the source if claiming a lib is "deprecated"
- **Bundle impact matters** in RN — note it for any swap that adds > 30kb
- **Temporal vs date-fns** — always ask the user, never assume (per global memory)
- **Mark every replacement as a suggestion**, not a directive — the user approves before any change
- Skip the action plan if there's nothing actionable
