---
description: Technical scaffold + Ralph setup for an Expo React Native app, derived from BUSINESS.md and DESIGN.md.
---

# /my-tech

> Technical scaffold + Ralph setup for an Expo React Native app.

## Input

Argument: path to business doc (e.g., `/my-tech ./docs/BUSINESS.md`)
Also reads `docs/DESIGN.md` if it exists.

## Output

- Fully scaffolded Expo project
- `.ralph/` directory ready for `ralph --monitor`
- Project `CLAUDE.md`

## Reference Files

This command uses supporting files in `~/.claude/references/my-tech/`:

- `dependencies.md` — Conditional dependency list
- `config-files.md` — All config file templates
- `lib-files.md` — All `src/lib/*.ts` exact code
- `patterns.md` — Code patterns, architecture, naming conventions
- `project-structure.md` — Folder structure + file templates

**Read all reference files before starting.**

## Workflow

1. Read BUSINESS.md (argument) and DESIGN.md (if exists)
2. Read all reference files in `~/.claude/references/my-tech/`
3. Ask technical questions in batches
4. Enter plan mode — present the full scaffold plan
5. After approval, **fetch current API docs via Context7** for each library in the scaffold
6. Scaffold everything — use Context7 docs as primary source, fallback code in reference files as secondary
7. Generate `.ralph/` for autonomous development
8. Run final checks

## Question Batches

### Batch 1: Backend & Auth

- **Backend**: Supabase (default) / local-only (SQLite) / none?
- **Auth methods**: Email/pwd, Apple, Google, magic link, none? (propose based on BUSINESS.md)
- **Database**: Supabase Postgres (default) / SQLite / none?

### Batch 2: Services

- **Error tracking**: Sentry (default) / none?
  - If Sentry: organization slug? project slug? (or leave as `{{SENTRY_ORG}}` / `{{SENTRY_PROJECT}}` placeholders)
- **Payments**: RevenueCat (if monetization in BUSINESS.md) / none?
- **OTA updates**: expo-updates (default)?
- **Force update**: Remote version check (default)?
- **Push notifications**: yes / no? (detect from BUSINESS.md)

### Batch 3: Preferences

- **Styling**: NativeWind (default, Tailwind 3) / UniWind (Tailwind 4, build-time, faster)?
- **i18n**: FR+EN (default) / EN only / custom?
- **Image handling**: Camera+gallery / gallery only / none?
  - If image: generate app-specific permission strings from BUSINESS.md context
- **Charts**: Victory Native / none?
- **Lists**: FlashList (default for large lists) / FlatList?
- **Navigation**: Stack-only / Tabs? (detect from BUSINESS.md)

### Batch 4: DevOps

- **EAS Build channels**: yes (default)?
- **Bundle ID / slug**: suggest from app name
- **Expo owner username**?
- **ASC App ID**: (for `eas submit`, or leave as `{{ASC_APP_ID}}` placeholder)
- **Generate Supabase migration SQL**?

## Scaffold Steps (after plan approval)

### 1. Project Init

**Do NOT use `create-expo-stack` or `create-expo-app`** — they fail in non-empty directories.

Instead, create `package.json` manually and install deps:

```bash
# Check latest Expo SDK version
npm view expo version

# Create minimal package.json
cat > package.json << 'EOF'
{
  "name": "{{APP_SLUG}}",
  "version": "1.0.0",
  "main": "expo-router/entry",
  "scripts": {}
}
EOF

# Install Expo + React Native
npx expo install expo react-native react-dom

# Fix all dependency versions to match SDK
npx expo install --fix
```

**Always use the latest Expo SDK.** Never pin to a specific version.

### 2. Install Dependencies

Install from `dependencies.md` based on user's answers. Then:

```bash
npx expo install --fix  # Align all versions with SDK
```

### 3. Create Config Files

From `config-files.md`, parameterized with:

- App name, slug, bundle ID from answers
- Colors from DESIGN.md tokens
- Navigation structure from BUSINESS.md
- Sentry org/project from Batch 2 answers
- If Sentry: use `getSentryExpoConfig` in metro.config.js

### 4. Create Placeholder Assets

Generate minimal PNG images to prevent launch warnings:

```bash
mkdir -p assets
python3 -c "
from PIL import Image
for name, size in [('icon', 1024), ('splash-icon', 200), ('adaptive-icon', 200), ('favicon', 48)]:
    img = Image.new('RGB', (size, size), '{{BACKGROUND_COLOR}}')
    img.save(f'assets/{name}.png')
"
```

### 5. Create Theme

`src/theme/tokens.ts` from DESIGN.md color tokens.

### 6. Create Lib Files

From `lib-files.md`, conditional on answers:

- Always: haptics.ts, toast.ts (sonner-native), logger.ts, env.ts, error-mapper.ts, config.ts
- If Supabase: supabase.ts, query-client.ts
- If Sentry: sentry.ts
- If i18n: i18n.ts
- If RevenueCat: revenue-cat.ts, pro-gate.ts, version.ts
- If notifications: notifications.ts (with all 5 handler fields)

### 7. Create Hooks

- `src/hooks/use-ota-update.ts` (if expo-updates)
- `src/hooks/use-force-update.ts` (if force update)

### 8. Create Screens

From BUSINESS.md screen map + DESIGN.md mockups:

- `src/app/_layout.tsx` — Root layout (with Sentry.wrap if Sentry, Toaster from sonner-native)
- `src/app/(auth)/` — Auth screens (if auth)
- `src/app/(tabs)/` — Tab screens (if tabs)
- `src/app/(modals)/` — Modal screens (full-page flows only, gestureEnabled: false)
- Stack screens for settings, history, etc.
- Every screen wrapped in SafeAreaView from react-native-safe-area-context
- Screens with inputs: wrap in KeyboardAvoidingView

### 9. Create Data Layer

From BUSINESS.md data model:

- `src/types/` — TypeScript interfaces for each entity
- `src/services/` — Service stubs (Supabase queries or SQLite)
- `src/hooks/` — TanStack Query hooks per entity (if Supabase)
- `src/stores/` — Zustand stores for local state
- **Persistence**: use `react-native-mmkv` (synchronous, ~30x faster, encryption support). Never use `AsyncStorage` — async, slow, unencrypted, deprecated for new projects. For sensitive data, use `expo-secure-store`.

### 10. Create i18n

- `src/locales/en.json` — All UI string keys (include paywall legal keys if payments)
- `src/locales/fr.json` — French translations
- Include connectivity keys if backend

### 11. Create UI Components

From patterns.md component templates:

- `src/components/ui/button.tsx` — Press animation + loading + CircularLoader
- `src/components/ui/card.tsx`
- `src/components/ui/text-input.tsx` — Android platform fixes (textAlignVertical, includeFontPadding)
- `src/components/ui/bottom-sheet.tsx` — TrueSheet wrapper (visible/onClose pattern)
- `src/components/ui/back-button.tsx` — ChevronLeft for stack screens (hitSlop={8})
- `src/components/ui/close-button.tsx` — X for modals (hitSlop={8})
- `src/components/ui/circular-loader.tsx` — SVG spinner for button loading states
- `src/components/ui/animated-header-scrollview.tsx` — iOS-style collapsing header
- `src/components/ui/connectivity-banners.tsx` — Only if backend (NetInfo + health check)

All animated components and TrueSheet internals use `StyleSheet.create()`, not NativeWind/UniWind.
Always use `cn()` from `src/lib/cn` for conditional classNames.
Always add `hitSlop` to icon-only and small text touchables.

### 12. Generate Legal Docs

From BUSINESS.md context, generate:

- `docs/legal/en/privacy-policy.md`
- `docs/legal/en/terms.md`
- `docs/legal/fr/privacy-policy.md`
- `docs/legal/fr/terms.md`

Content derived from: app name, data practices, third-party SDKs, payment terms.
For local-only apps: "No data collected, everything stays on device."
Always mention Sentry (crash data) and RevenueCat (purchase data) if enabled.

### 13. Generate .env.example

From enabled services, create `.env.example` with all required env vars as empty placeholders.

### 14. Git Hooks

```bash
npx husky init
# pre-commit: lint-staged
# commit-msg: commitlint
```

### 15. Generate CLAUDE.md

Project-specific CLAUDE.md with:

- Stack description
- File structure
- Available scripts
- Coding patterns (reference patterns.md)
- Testing instructions

## Ralph Integration

### 16. Set up Ralph

Run the Ralph scaffolding to create the `.ralph/` directory structure:

```bash
mkdir -p .ralph/{specs/stdlib,examples,logs,docs/generated}
cp ~/.ralph/templates/PROMPT.md .ralph/
cp ~/.ralph/templates/fix_plan.md .ralph/
cp ~/.ralph/templates/AGENT.md .ralph/
cp ~/.ralph/templates/ralphrc.template .ralphrc
```

Then **customize** each file with project-specific content:

**`.ralphrc`**: Update with project values:

- `PROJECT_NAME` = app name from BUSINESS.md
- `PROJECT_TYPE` = "typescript"
- `ALLOWED_TOOLS` = adapt for Expo (add `Bash(npx expo *)`, `Bash(npx expo-doctor *)`)

**`.ralph/PROMPT.md`**: Replace template content with:

- Context section from BUSINESS.md
- Tech stack from scaffold answers
- **Coding rules from user's global CLAUDE.md**: DRY, KISS, YAGNI, no `any`, absolute imports, max 30 lines/function, kebab-case files, conventional commits
- Task workflow: pick task -> write test -> implement -> `npm run check` -> mark done
- Keep the Ralph status reporting block from the template (CRITICAL for Ralph loop)

**`.ralph/AGENT.md`**: Replace template commands with actual project commands:

- `npm install` — Install dependencies
- `npm run check` — Run lint + typecheck + test (MUST pass)
- `npm start` — Start Expo dev server
- `npx expo-doctor@latest` — Check for Expo issues
- `npm run format` — Format code with Prettier
- Keep the Feature Development Quality Standards section from the template

**`.ralph/fix_plan.md`**: Generate from BUSINESS.md P0/P1/P2 features:

- **High Priority**: Core data layer, main screens with real data, core user flows
- **Medium Priority**: Payments/paywall, onboarding, settings, notifications, history
- **Low Priority**: Animations polish, accessibility, performance optimization
- **Completed**: Mark scaffold items as done `[x]`

**`.ralph/specs/requirements.md`**: Copy relevant sections from BUSINESS.md.

**`.ralph/specs/` (additional)**: If using Supabase, generate `supabase-migration.sql` from data model.

## Final Checks

### 17. Verify

```bash
npx expo-doctor@latest
npm run check  # lint + typecheck + test
```

Fix any issues found.

### 18. Initial Commit

```bash
git add -A
git commit -m "feat: initial project scaffold"
```

## Rules

- Read ALL reference files before asking questions
- Propose defaults aggressively — minimize questions
- **Always use latest Expo SDK** — run `npm view expo version` before scaffold
- **Never use create-expo-stack or create-expo-app** — create package.json manually
- **Context7 first**: For every library used, fetch current docs via Context7 before generating code. Reference files contain specs (what to build) + fallback code (may be outdated). If Context7 shows the API changed, adapt. If unchanged, use fallback as-is.
- Every file must follow patterns.md specs
- Config files must match config-files.md specs
- Lib files must match lib-files.md specs
- Screen stubs must include Tailwind classes (NativeWind or UniWind) from DESIGN.md
- Every screen wrapped in SafeAreaView (from react-native-safe-area-context)
- Screens with inputs: KeyboardAvoidingView
- Use TrueSheet for overlays < 70% screen. Modal only for full-page flows
- Use `cn()` from `src/lib/cn` for all conditional classNames (never template literals)
- Use `StyleSheet` for Reanimated animations and TrueSheet (not NativeWind/UniWind)
- Use `sonner-native` for toasts (not react-native-toast-message)
- Add `hitSlop` to all icon-only and small text touchables
- Always create `src/lib/cn.ts` (clsx wrapper for className concatenation)
- `npm run check` must pass before committing
