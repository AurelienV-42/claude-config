---
description: Changelog entry + conventional commit on Claude's session files only — no pre-commit side-effect analysis. Use for trivial / fast commits.
---

# /commit-simple

> Changelog + commit, no pre-commit analysis. Use when you don't need side-effect checks (typos, comments, formatting, trivial edits).

## Input

No argument needed.

## Workflow

1. Build the **session file list**: files Claude edited/created/moved in THIS session (Edit, Write, MultiEdit, NotebookEdit, `mv`/`rm` via Bash).
2. If empty, abort with "No Claude changes in this session."
3. Run `git status --short` and drop any session file that is clean.
4. Stage ONLY those files explicitly: `git add -- <file1> <file2> ...`. **Never** `git add -A`, `git add .`, or `git add -u`.
5. Read `CHANGELOG.md`. Determine current version from the latest `## x.y.z` heading. If no heading exists, ask — never bump or invent a version.
6. Generate changelog entries for what Claude did in this session. Append under the current version heading. Stage `CHANGELOG.md`.
7. Run `git diff --cached --name-only`. Verify it matches session files + `CHANGELOG.md`. If extra files, abort and report.
8. Generate a conventional commit message from the changelog entries.
9. Commit only the staged files. Show the commit hash.

## Changelog Format

```markdown
# Changelog

## 0.3.0

- Added /commit-simple
- Fixed typo in README

## 0.2.0

- Added initial setup
```

### Rules for entries

- One line per change, prefix with `Added`, `Fixed`, `Changed`, or `Removed`
- Short and descriptive, no sub-lists, no multi-line

## Commit Message

Conventional commits, derived from changelog entries:

- All `Added` → `feat: ...`
- All `Fixed` → `fix: ...`
- Mixed → `feat: ...`
- All `Removed` → `refactor: ...`
- All `Changed` → `refactor: ...`

Title only, max 72 chars.

## Rules

- NEVER bump the version. The user manages versioning manually.
- NEVER create a new version heading. If no heading exists, ask.
- If `CHANGELOG.md` doesn't exist, create it with `# Changelog` and ask for the version.
- NEVER add "Co-Authored-By", "Created with Claude", or any AI attribution.
- NEVER use `git add -A`, `git add .`, or `git add -u` — always stage by explicit path.
- If unsure whether a modified file came from this session, exclude it.
- If you need side-effect / cross-file impact analysis, use `/commit` instead.
