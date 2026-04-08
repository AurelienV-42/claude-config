# /pre-commit-check

> AI-powered side-effect analysis on staged files before committing.

## Input

No argument needed. Analyzes staged changes vs current branch.

## Workflow

1. Get all changes: `git diff HEAD` (staged + unstaged). If no output, also check `git status --short` for untracked files.
2. If no changes at all, abort with message "No changes found."
3. For each changed file, read the FULL file (not just the diff) to understand context
4. Also read files that import or are imported by the changed files (1 level deep)
5. Analyze for side effects (see checklist below)
6. Report findings or give the green light

## Side-Effect Checklist

Focus ONLY on potential bugs and unintended side effects. NOT style, NOT lint, NOT formatting.

### Data Flow

- Changed function signature? Check all callers still pass correct args
- Changed return type/shape? Check all consumers handle it
- Renamed/removed export? Check no other file imports it
- Changed default value? Could break existing behavior relying on old default

### State & Reactivity (if React/RN)

- Changed hook dependencies? Could cause infinite loops or stale closures
- Changed state shape? Check all readers of that state
- Removed/renamed context value? Check all consumers
- Changed query key? Could break cache invalidation

### Async & Timing

- Added async to previously sync function? Callers may not await
- Changed error handling? Could swallow errors or crash differently
- Removed cleanup in useEffect? Potential memory leak

### Database & API

- Changed DB query/mutation? Check schema compatibility
- Changed API request shape? Check backend contract
- Changed validation rules? Could allow/reject data differently

### Logic

- Changed conditional logic (if/switch)? Check edge cases still handled
- Changed loop bounds? Off-by-one risks
- Removed null/undefined check? Could crash on missing data

### Error Handling

- New async call without try/catch or .catch()? Could crash silently
- New API/DB call without error handling? User sees raw error or white screen
- Removed existing error handling? Was it protecting something?
- Missing error state in UI? (loading works but error shows nothing)

### i18n

- New user-facing string hardcoded instead of using translation key?
- Changed existing translated string to hardcoded text?
- New error message shown to user without i18n key?

### Type Safety

- Added `as any`, `@ts-ignore`, or `@ts-expect-error`? Flag as WARN
- Widened a type (e.g. specific type to `string`)? Check consumers

### Race Conditions

- Two mutations on same resource without guard/lock?
- State update after async call without checking component still mounted?
- Concurrent writes to same DB row without optimistic locking?

### Env-Dependent

- Code assumes dev/prod without checking env?
- Hardcoded URL/port that differs between environments?
- Feature flag or config value that only works in one env?

## Output Format

```
## Pre-Commit Check

### Status: OK | WARN | BLOCK

### Issues Found (if any)

#### [BLOCK] file.tsx:42
Changed `getUserById` return type from `User` to `User | null`.
3 callers don't handle null: `profile.tsx:15`, `settings.tsx:8`, `header.tsx:22`.

#### [WARN] api.ts:30
Removed `try/catch` around `fetch`. If network fails, error now propagates to caller.

### Files Analyzed
- src/foo.ts (staged - modified)
- src/bar.ts (dependency - imports foo)
```

## Severity

| Level | Meaning                                      | Action                   |
| ----- | -------------------------------------------- | ------------------------ |
| BLOCK | Will likely break something                  | Don't commit until fixed |
| WARN  | Might break something, needs human judgement | Review before committing |
| OK    | No side effects detected                     | Safe to commit           |

## Rules

- Be FAST: read only what's needed, don't explore the whole codebase
- No false positives: if unsure, don't flag it
- No style/lint/format feedback - that's handled elsewhere
- Focus on things that tests might NOT catch (cross-file side effects, contract changes)
- If the diff is trivial (typo, comment, formatting), just say OK immediately
- Max 1 level of dependency depth (files that directly import/export from changed files)
- Always show which files were analyzed for transparency
