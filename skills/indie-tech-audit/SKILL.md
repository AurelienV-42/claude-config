# /indie-tech-audit

> Audit an existing Expo RN project against indie-3 standards, show diffs, generate `.ralph/` with accepted fixes.

## Input

No argument required — audits the current working directory.

Optional flags (pass as argument string):

- `--skip-deps` — Skip dependency audit
- `--skip-config` — Skip config file audit
- `--skip-patterns` — Skip code pattern audit
- `--skip-structure` — Skip project structure audit
- `--skip-lib` — Skip lib file audit

## Output

- Grouped audit report with severity levels
- Interactive acceptance of fixes
- `.ralph/` directory with only accepted items as tasks

## Reference Files

This skill references indie-3's standards — **read all 5 before starting**:

- `../indie-3-plan-dev/dependencies.md`
- `../indie-3-plan-dev/config-files.md`
- `../indie-3-plan-dev/lib-files.md`
- `../indie-3-plan-dev/patterns.md`
- `../indie-3-plan-dev/project-structure.md`

## Workflow

### Step 1: Load Standards

Read all 5 reference files from `../indie-3-plan-dev/`. These are the source of truth.

### Step 2: Scan Existing Project

Gather project state:

```
package.json          — deps, scripts, name, version
tsconfig.json         — compiler options
app.config.ts         — Expo config
babel.config.js       — Babel plugins
metro.config.js       — Metro bundler config
tailwind.config.js    — NativeWind config
eslint.config.*       — ESLint config
.prettierrc*          — Prettier config
commitlint.config.*   — Commitlint config
jest.config.* / vitest.config.*  — Test config
.husky/               — Git hooks
src/lib/ or src/shared/utils/    — Utility files
src/ structure        — Folder layout
CLAUDE.md             — Project instructions
.env.example          — Env var declarations
```

Also scan for patterns in use:

- Import style (relative vs absolute)
- Styling approach (NativeWind vs StyleSheet)
- State management (Zustand, TanStack Query, etc.)
- Navigation structure (Expo Router layout)
- Component patterns (SafeAreaView wrapping, hitSlop, etc.)

### Step 3: Diff Against Standards

Compare across 5 dimensions. Skip any dimension the user flagged with `--skip-*`.

#### 3a. Dependencies (from dependencies.md)

- **Missing core deps**: packages that should always be installed
- **Missing conditional deps**: packages needed based on detected features (e.g., Sentry in package.json means sentry-expo should exist)
- **Unnecessary deps**: packages not in the standard list that may conflict or bloat
- **Version alignment**: whether `npx expo install --fix` has been run
- **Missing scripts**: standard scripts (check, format, lint, typecheck, test) not in package.json

#### 3b. Config Files (from config-files.md)

For each config file in the reference:

- **Missing**: config file doesn't exist at all
- **Divergent**: config exists but key settings differ from template
- **Extra**: non-standard config files that may conflict

Compare key fields, not exact match. Focus on:

- tsconfig: `strict`, `paths`, `baseUrl`, `moduleResolution`
- ESLint: rules, plugins, extends
- Babel: plugins list
- Metro: resolver config, Sentry wrapping
- Tailwind: content paths, theme extension
- app.config: plugins, scheme, orientation, permissions

#### 3c. Project Structure (from project-structure.md)

- **Missing dirs**: standard directories not present
- **Missing files**: key files (e.g., `_layout.tsx`, error boundary) not present
- **Extra top-level**: non-standard top-level dirs that may indicate structural drift
- **Naming**: files not following kebab-case convention

#### 3d. Lib Files (from lib-files.md)

For each lib/util file in the reference:

- **Missing**: utility doesn't exist
- **Divergent**: utility exists but implementation differs significantly (missing error handling, different API)
- **Wrong location**: utility exists but not in expected path

Focus on: cn, haptics, toast, logger, env, error-mapper, config, supabase client, query client, i18n setup.

#### 3e. Patterns (from patterns.md)

Sample up to 10 files across the codebase and check:

- **Import style**: relative imports where absolute aliases exist
- **Styling**: `StyleSheet.create()` where NativeWind should be used (exception: animated components)
- **className concatenation**: template literals instead of `cn()` from `src/lib/cn`
- **SafeAreaView**: screens not wrapped in SafeAreaView
- **hitSlop**: icon-only touchables missing hitSlop
- **Console usage**: `console.*` instead of logger utility
- **Hardcoded strings**: UI text not using i18n `t()` function
- **Error display**: raw backend errors shown to users instead of i18n keys
- **Component patterns**: missing loading states, missing error boundaries

### Step 4: Present Differences

Group findings by dimension. Within each dimension, sort by severity:

```
## 1. Dependencies
### CRITICAL
- [ ] Missing `error-mapper` — no error boundary for API calls

### HIGH
- [ ] Missing `expo-updates` — no OTA update capability
- [ ] `npx expo install --fix` not run — version mismatches detected

### MEDIUM
- [ ] Missing `commitlint` — no commit message enforcement

### LOW
- [ ] Missing placeholder assets (icon.png, splash-icon.png)

## 2. Config Files
### HIGH
- [ ] tsconfig.json: missing path aliases (@features/*, @shared/*)
...
```

**Severity definitions**:

- **CRITICAL**: Security risk, crash risk, data loss risk (e.g., missing error-mapper, secrets in code, no error boundary)
- **HIGH**: Architecture mismatch that will cause maintenance pain (e.g., relative imports everywhere, missing SafeAreaView, no state management pattern)
- **MEDIUM**: Convention deviation that reduces consistency (e.g., wrong naming convention, missing hitSlop, StyleSheet where NativeWind expected)
- **LOW**: Nice-to-have alignment (e.g., missing placeholder assets, missing optional scripts, extra comments)

### Step 5: Interactive Acceptance

Use `AskUserQuestion` with multi-select per dimension:

```
For each dimension that has findings:
  "Which [dimension] items should be fixed?"
  Options: each finding as a selectable item, grouped by severity
  Include "All CRITICAL + HIGH" as a convenience option
  Include "Skip this dimension" option
```

Present one dimension at a time to avoid overwhelming.

### Step 6: Generate `.ralph/`

Only generate if the user accepted at least one item.

#### 6a. Create directory structure

```bash
mkdir -p .ralph/{specs/stdlib,examples,logs,docs/generated}
```

#### 6b. Copy and customize templates

**`.ralphrc`** — Copy from `~/.ralph/templates/ralphrc.template`, then update:

- `PROJECT_NAME` = name from package.json
- `PROJECT_TYPE` = "typescript"
- `ALLOWED_TOOLS` = add `Bash(npx expo *)`, `Bash(npx expo-doctor *)`, `Bash(npx expo install *)` to defaults

**`.ralph/PROMPT.md`** — Copy from `~/.ralph/templates/PROMPT.md`, then replace template content with:

- Context: app name, description from package.json, detected features (auth, payments, i18n, etc.)
- Tech stack: detected from package.json (Expo SDK version, DB, state management, styling, testing)
- Coding rules: DRY, KISS, YAGNI, no `any`, absolute imports, max 30 lines/function, kebab-case files, conventional commits (from patterns.md)
- Task workflow: pick task -> implement -> `npm run check` -> mark done
- **Keep the Ralph status reporting block from the template** (everything from `## Status Reporting` onwards)

**`.ralph/AGENT.md`** — Copy from `~/.ralph/templates/AGENT.md`, then replace commands with detected scripts from package.json:

- List each script from `package.json.scripts` with description
- Highlight `npm run check` as the mandatory pass gate
- Add `npx expo-doctor@latest` for Expo health check
- **Keep the Feature Development Quality Standards section from the template**

**`.ralph/fix_plan.md`** — Generate from accepted items only:

```markdown
# Ralph Fix Plan

## High Priority

- [ ] [CRITICAL accepted item 1]
- [ ] [CRITICAL accepted item 2]
- [ ] [HIGH accepted item 1]

## Medium Priority

- [ ] [MEDIUM accepted item 1]
- [ ] [MEDIUM accepted item 2]

## Low Priority

- [ ] [LOW accepted item 1]

## Completed

- [x] Initial audit completed

## Notes

- Generated by indie-tech-audit on {{date}}
- Based on indie-3 standards
- Only contains user-accepted items
```

Each task should be specific and actionable. Not "fix imports" but "Refactor src/features/auth/login.tsx to use @features/ absolute import alias".

#### 6c. Generate specs

**`.ralph/specs/requirements.md`** — Summarize the audit findings:

- What the project does (from package.json + CLAUDE.md)
- Current state (what's already aligned)
- Target state (what the accepted fixes will achieve)
- Standards reference: "See ~/.claude/skills/indie-3-plan-dev/\*.md"

### Step 7: Summary

Print a summary:

```
Audit complete.

Accepted: X items (Y critical, Z high, W medium, V low)
Rejected: N items
Generated: .ralph/ directory with fix_plan.md

Next steps:
  1. Review .ralph/fix_plan.md
  2. Run `ralph --monitor` to start autonomous fixes
  3. Or fix items manually following the plan
```

## Rules

- **Read ALL 5 reference files before scanning** — they are the source of truth
- **Never copy reference file content into .ralph/** — reference by path if needed
- **Don't fix anything during audit** — only report and plan
- **Be specific in findings** — include file paths and line numbers where possible
- **Respect --skip flags** — completely omit skipped dimensions
- **If `.ralph/` already exists**, ask user: merge into existing fix_plan.md or overwrite?
- **Auto-detect services** from package.json (Sentry, RevenueCat, Supabase, etc.) — don't ask
- **Don't audit node_modules, .expo, build artifacts**
- **Config comparison is structural**, not exact string match — focus on important fields
- **Pattern sampling**: check at most 10 representative files, not the entire codebase
