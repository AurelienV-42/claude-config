# /cc

> Changelog + Commit in one shot.

## Input

No argument needed. Works on staged changes.

## Workflow

1. Run `git diff --cached` to get staged changes
2. If nothing staged, abort with "Nothing staged."
3. Read `CHANGELOG.md` at project root
4. Determine current version from the latest `## x.y.z` heading
5. Generate changelog entries for what was done in this session
6. Append entries under the current version heading
7. If the version heading doesn't exist yet, ask the user to create it first
8. Stage `CHANGELOG.md`
9. Generate a conventional commit message from the changelog entries
10. Commit everything (code + changelog)
11. Show the commit hash and changelog entry

## Changelog Format

```markdown
# Changelog

## 0.3.0

- Added /pre-commit-check skill for AI side-effect analysis
- Fixed permissions syntax in settings.json

## 0.2.0

- Added initial setup
```

### Rules for entries

- One line per change, prefix with `Added`, `Fixed`, `Changed`, or `Removed`
- Keep entries short and descriptive
- No sub-lists, no multi-line entries
- Only describe what Claude did in this session, not everything in the diff

## Commit Message

Derive from changelog entries. Use conventional commits format:

- If all entries are "Added" -> `feat: ...`
- If all entries are "Fixed" -> `fix: ...`
- Mixed -> `feat: ...` (prefer feat)
- If all entries are "Removed" -> `refactor: ...`
- If all entries are "Changed" -> `refactor: ...`

Keep commit message to 1 line (title only), max 72 chars. If multiple changes, summarize.

## Rules

- NEVER bump the version. The user manages versioning manually.
- NEVER create a new version heading. If no heading exists, ask the user.
- If `CHANGELOG.md` doesn't exist, create it with a `# Changelog` heading and ask the user for the version number.
- Only log what was done in the current Claude session, not pre-existing staged changes from before the session.
- Always stage CHANGELOG.md before committing.
- NEVER add "Co-Authored-By", "Created with Claude", or any AI attribution in commit messages
