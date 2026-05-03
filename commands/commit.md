---
description: Pre-commit side-effect analysis + changelog entry + conventional commit, on Claude's session files only.
---

# /commit

> Pre-commit side-effect analysis + changelog + commit, in one shot.

Analyzes Claude's session changes for bugs, then commits ONLY those files with a generated changelog entry and conventional commit message.

## Input

No argument needed.

## Workflow

### Phase 1 — Side-Effect Analysis

1. Build the **session file list**: files Claude edited/created/moved in THIS session (Edit, Write, MultiEdit, NotebookEdit, `mv`/`rm` via Bash).
2. If the session file list is empty, abort with "No Claude changes in this session."
3. Run `git status --short` and drop any session file that is clean.
4. For each changed file, read the FULL file (not just the diff).
5. Read files that import or are imported by the changed files (1 level deep, max).
6. Run side-effect checks (see checklist below).
7. If status = `BLOCK`: print findings, abort. The user must fix before committing.
8. If status = `WARN`: print findings, ask the user "Proceed anyway? (y/n)".
9. If status = `OK`: continue silently to Phase 2.

### Phase 2 — Stage & Changelog

10. Stage ONLY the session files explicitly by path: `git add -- <file1> <file2> ...`. **Never** `git add -A`, `git add .`, or `git add -u` (other Claude instances may be on the same branch in parallel).
11. Read `CHANGELOG.md` at project root.
12. Determine current version from the latest `## x.y.z` heading. If no heading exists, ask the user to create one — never bump or invent a version.
13. Generate changelog entries for what Claude did in this session. Append under the current version heading. Stage `CHANGELOG.md`.
14. Run `git diff --cached --name-only`. Verify it matches session files + `CHANGELOG.md`. If extra files appear, abort and report — likely from another agent.

### Phase 3 — Commit

15. Generate a conventional commit message from the changelog entries.
16. Commit only the staged files.
17. Show the commit hash and changelog entry.

## Side-Effect Checklist

Focus ONLY on potential bugs and unintended side effects. NOT style, NOT lint, NOT formatting.

### Data Flow

- Changed function signature? Check all callers still pass correct args
- Changed return type/shape? Check all consumers handle it
- Renamed/removed export? Check no other file imports it
- Changed default value? Could break behavior relying on old default

### State & Reactivity (React/RN)

- Changed hook dependencies? Could cause infinite loops or stale closures
- Changed state shape? Check all readers
- Removed/renamed context value? Check all consumers
- Changed query key? Could break cache invalidation

### Async & Timing

- Added async to previously sync function? Callers may not await
- Changed error handling? Could swallow errors or crash differently
- Removed cleanup in useEffect? Potential memory leak

### Database & API

- Changed DB query/mutation? Schema compat?
- Changed API request shape? Backend contract?
- Changed validation rules? Could allow/reject data differently

### Logic

- Changed conditional logic (if/switch)? Edge cases still handled?
- Changed loop bounds? Off-by-one
- Removed null/undefined check? Could crash on missing data

### Error Handling

- New async call without try/catch or `.catch()`?
- New API/DB call without error handling?
- Removed existing error handling — was it protecting something?
- Missing error state in UI?

### i18n

- New user-facing string hardcoded?
- Existing translated string changed to hardcoded text?
- New error message shown without i18n key?

### Type Safety

- Added `as any`, `@ts-ignore`, or `@ts-expect-error`? → WARN
- Widened a type? Check consumers

### Race Conditions

- Two mutations on same resource without guard?
- State update after async without mounted check?
- Concurrent writes without locking?

### Env-Dependent

- Code assumes dev/prod without checking env?
- Hardcoded URL/port that differs between envs?

## Severity

| Level | Meaning                                      | Action                |
| ----- | -------------------------------------------- | --------------------- |
| BLOCK | Will likely break something                  | Abort commit          |
| WARN  | Might break something, needs human judgement | Ask user, then commit |
| OK    | No side effects detected                     | Commit silently       |

## Analysis Output (only if WARN/BLOCK)

```
## Pre-Commit Check

### Status: WARN | BLOCK

#### [BLOCK] file.tsx:42
Changed `getUserById` return type from `User` to `User | null`.
3 callers don't handle null: `profile.tsx:15`, `settings.tsx:8`, `header.tsx:22`.

#### [WARN] api.ts:30
Removed `try/catch` around `fetch`. If network fails, error now propagates to caller.

### Files Analyzed
- src/foo.ts (staged - modified)
- src/bar.ts (dependency - imports foo)
```

## Changelog Format

```markdown
# Changelog

## 0.3.0

- Added /commit slash command merging pre-commit-check + cc
- Fixed permissions syntax in settings.json

## 0.2.0

- Added initial setup
```

### Rules for entries

- One line per change, prefix with `Added`, `Fixed`, `Changed`, or `Removed`
- Short and descriptive, no sub-lists, no multi-line
- Only describe what Claude did in this session, not everything in the diff

## Commit Message

Conventional commits, derived from changelog entries:

- All `Added` → `feat: ...`
- All `Fixed` → `fix: ...`
- Mixed → `feat: ...` (prefer feat)
- All `Removed` → `refactor: ...`
- All `Changed` → `refactor: ...`

Title only, max 72 chars.

## Rules

- Be FAST in Phase 1: read only what's needed, don't explore the whole codebase
- No false positives: if unsure in Phase 1, don't flag it
- No style/lint/format feedback — handled elsewhere
- If the diff is trivial (typo, comment, formatting), skip Phase 1 detail and go straight to Phase 2
- Max 1 level of dependency depth
- NEVER bump the version. The user manages versioning manually.
- NEVER create a new version heading. If no heading exists, ask.
- If `CHANGELOG.md` doesn't exist, create it with `# Changelog` and ask for the version.
- NEVER add "Co-Authored-By", "Created with Claude", or any AI attribution in commit messages.
- NEVER use `git add -A`, `git add .`, or `git add -u` — always stage by explicit path.
- If unsure whether a modified file came from this session, exclude it.
