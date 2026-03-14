# Dependencies

Install conditionally based on user answers.

**Important**: Always use the latest Expo SDK. Before scaffolding, run `npm view expo version` to confirm. After all deps are installed, run `npx expo install --fix` to align versions.

**Before installing, fetch docs via Context7 for each major library to verify package names and install commands are still current.** Package names and install methods can change between major versions.

## Core (always install)

```bash
# Navigation
npx expo install expo-router expo-linking expo-constants expo-status-bar react-native-screens react-native-safe-area-context

# Styling — choose one:
# If NativeWind:
npm install nativewind tailwindcss@^3.4 postcss autoprefixer
# If UniWind:
# npm install uniwind tailwindcss
npx expo install react-native-reanimated react-native-worklets

# UI essentials
npx expo install expo-haptics expo-image react-native-gesture-handler expo-font
npm install @lodev09/react-native-true-sheet lucide-react-native react-native-svg
npm install sonner-native clsx

# Animation deps (for AnimatedHeaderScrollView, CircularLoader)
npx expo install expo-linear-gradient expo-blur
npm install @react-native-masked-view/masked-view react-native-easing-gradient

# Storage
npx expo install expo-secure-store @react-native-async-storage/async-storage
```

## State Management (always)

```bash
npm install zustand
```

## Backend: Supabase (if backend=supabase)

> Fetch `@supabase/supabase-js` docs via Context7 for current install command.

```bash
npm install @supabase/supabase-js @tanstack/react-query
npm install @react-native-community/netinfo
```

## Local DB: SQLite (if backend=local)

```bash
npx expo install expo-sqlite
```

## Auth (conditional)

```bash
# If auth includes Apple
npx expo install expo-apple-authentication

# If auth includes Google
npx expo install expo-auth-session expo-crypto expo-web-browser

# If auth includes magic link
# No extra deps — handled by Supabase
```

## Payments (if monetization != free)

> Fetch `react-native-purchases` docs via Context7 for current install command.

```bash
npm install react-native-purchases
```

## i18n (if multi-language)

```bash
npm install i18next react-i18next
npx expo install expo-localization
```

## Image Handling (conditional)

```bash
# If camera+gallery
npx expo install expo-image-picker expo-camera expo-media-library expo-image-manipulator

# If gallery only
npx expo install expo-image-picker expo-image-manipulator
```

## Charts (if needed)

```bash
npm install victory-native
```

## Lists (if large lists)

```bash
npm install @shopify/flash-list
```

## OTA Updates (if enabled)

```bash
npx expo install expo-updates
```

## Error Tracking (if sentry)

> Fetch `@sentry/react-native` docs via Context7 for current install command and required peer deps.

```bash
npx expo install @sentry/react-native
# Hoist promise polyfill for Metro (Sentry requires promise/setimmediate/done,
# but RN 0.81+ nests it inside react-native/node_modules/)
npm install promise
```

## Notifications (if push notifications in BUSINESS.md)

```bash
npx expo install expo-notifications expo-device
```

## Clipboard (if needed)

```bash
npx expo install expo-clipboard
```

## Dev Dependencies (always)

```bash
npm install -D typescript @types/react @types/react-native
npm install -D eslint @eslint/js typescript-eslint eslint-plugin-react eslint-plugin-react-hooks
npm install -D prettier eslint-config-prettier eslint-plugin-prettier
npm install -D vitest @testing-library/react-native
npm install -D husky lint-staged @commitlint/cli @commitlint/config-conventional
```

## Scripts (package.json)

```json
{
  "scripts": {
    "start": "expo start",
    "android": "expo start --android",
    "ios": "expo start --ios",
    "web": "expo start --web",
    "lint": "eslint src/",
    "lint:fix": "eslint src/ --fix",
    "typecheck": "tsc --noEmit",
    "test": "vitest run",
    "test:watch": "vitest",
    "check": "npm run lint && npm run typecheck && npm run test",
    "format": "prettier --write 'src/**/*.{ts,tsx}'",
    "prepare": "husky"
  }
}
```
