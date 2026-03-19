# Global Development Guidelines

## Communication

- Be extremely concise, sacrifice grammar for brevity
- No emojis unless requested
- Ask before committing

## Mandatory Workflow

1. Write failing test first (TDD)
2. Make minimal code to pass
3. Run checks (lint + typecheck + test)
4. Fix errors, repeat step 3
5. Only then explain

**Task is NOT complete until all checks pass.**

## Principles

- **DRY**: Don't Repeat Yourself
- **KISS**: Keep It Simple, Stupid
- **YAGNI**: You Aren't Gonna Need It
- No over-engineering, no premature abstraction
- Delete unused code, no backward-compat hacks

## Code Quality

- Zero `any` in TypeScript
- Explicit types on function params/returns
- Absolute imports only, never relative
- Max 30 lines per function
- Comments only for complex business logic

## Naming

| Type      | Convention      | Example            |
| --------- | --------------- | ------------------ |
| Files     | kebab-case      | `auth.service.ts`  |
| Classes   | PascalCase      | `AuthService`      |
| Functions | camelCase       | `validatePassword` |
| Constants | SCREAMING_SNAKE | `MAX_ATTEMPTS`     |
| DB tables | snake_case      | `user_session`     |

## Imports

- No barrel files (index.ts re-exports) - import from source directly
- Reduces bundle size, improves tree-shaking, clearer imports

## i18n

- Never hardcode UI strings
- Backend errors aren't translated - map to i18n keys

## Error Messages

- Never display raw backend errors to users
- Always use i18n translation keys for user-facing errors

## Dynamic Values

- Don't hardcode values that can change (colors, config, etc.) in CLAUDE.md
- Reference source files instead: "See `src/theme/colors.ts`"

## Documentation

- Complex business logic may be documented in `docs/` directory
- Check for relevant docs before working on a subject

## Comments

- Minimal to none—code should be self-explanatory
- Only for complex business logic
- Short and concise when needed
- No JSDoc unless public API
- No commented-out code

## Git

- Never commit with failing tests/lint
- Conventional commits: feat:, fix:, refactor:, test:, docs:
- Branch: feat/, fix/, refactor/, test/
- NEVER add "Co-Authored-By", "Created with Claude", or any AI attribution in commit messages

## MCP Tools

Context7 - Library Docs

Always use before implementing. Don't rely on training data for library APIs—fetch current docs.

## Testing

- Unit tests alongside source in **tests**/
- Mock external dependencies
- Never hit real DB/API in unit tests

## Security

- No secrets in code
- Validate at system boundaries
- OWASP top 10 awareness
- Never read .env files

## Tools (if exists,run before considering done)

```bash
npm run check    # or equivalent (lint + typecheck + test)
npm run format   # prettier
npm run build    # build the project
```

**Key differences from project CLAUDE.md:**

- Root = universal principles (applies everywhere)
- Project = specific stack, paths, tables, scripts, env vars

## Plans

At the end of each plans, give me a list of unanswered questions. Keep it short and concise.
