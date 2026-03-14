# Config Files

All config files to generate. Replace `{{placeholders}}` with actual values.

**Before generating any config that wraps a library, fetch its current API via Context7.** Use specs as requirements, fallback code only if Context7 is unavailable or confirms API unchanged.

## app.config.ts

**Library**: `expo/config`
**Purpose**: Expo app configuration
**Spec**:

- Dynamic config (`ExpoConfig` from `expo/config`)
- App name, slug, bundle ID, orientation portrait
- New architecture enabled
- Splash screen with background color
- Plugins array: conditional on enabled services
- Extra: EAS project ID + env vars for services

> Fetch `expo` docs via Context7 before generating. Plugin config syntax changes between SDK versions.

**Fallback** (verify API):

```typescript
import { ExpoConfig, ConfigContext } from "expo/config";

export default ({ config }: ConfigContext): ExpoConfig => ({
  ...config,
  name: "{{APP_NAME}}",
  slug: "{{APP_SLUG}}",
  version: "1.0.0",
  orientation: "portrait",
  icon: "./assets/icon.png",
  userInterfaceStyle: "automatic",
  newArchEnabled: true,
  scheme: "{{APP_SLUG}}",
  splash: {
    image: "./assets/splash-icon.png",
    resizeMode: "contain",
    backgroundColor: "{{BACKGROUND_COLOR}}",
  },
  ios: {
    supportsTablet: false,
    bundleIdentifier: "{{BUNDLE_ID}}",
    infoPlist: {
      ITSAppUsesNonExemptEncryption: false,
    },
  },
  android: {
    adaptiveIcon: {
      foregroundImage: "./assets/adaptive-icon.png",
      backgroundColor: "{{BACKGROUND_COLOR}}",
    },
    package: "{{BUNDLE_ID}}",
  },
  web: {
    favicon: "./assets/favicon.png",
  },
  plugins: [
    "expo-router",
    "expo-secure-store",
    "expo-localization",
    "expo-font",
    // If SQLite: 'expo-sqlite',
    // If Sentry: ['@sentry/react-native/expo', { url: 'https://sentry.io/', project: '{{SENTRY_PROJECT}}', organization: '{{SENTRY_ORG}}' }],
    // If notifications: ['expo-notifications', { sounds: [] }],
    // If image-picker: ['expo-image-picker', { photosPermission: '...', cameraPermission: '...', microphonePermission: false }],
  ],
  experiments: {
    typedRoutes: true,
  },
  extra: {
    eas: {
      projectId: "{{EAS_PROJECT_ID}}",
    },
  },
  // If expo-updates:
  // updates: { url: 'https://u.expo.dev/{{EAS_PROJECT_ID}}' },
  // runtimeVersion: { policy: 'appVersion' },
});
```

## eas.json

No library dependency — use as-is. Replace placeholders.

```json
{
  "cli": {
    "version": ">= 12.0.0",
    "promptToConfigurePushNotifications": false,
    "appVersionSource": "remote"
  },
  "build": {
    "production": {
      "env": { "APP_NAME": "{{APP_NAME}}" },
      "ios": { "resourceClass": "m-medium" },
      "autoIncrement": true,
      "channel": "production"
    },
    "development": {
      "env": { "APP_NAME": "{{APP_NAME}} (Dev)" },
      "developmentClient": true,
      "distribution": "internal",
      "ios": { "resourceClass": "m-medium" },
      "channel": "development"
    },
    "development-simulator": {
      "env": { "APP_NAME": "{{APP_NAME}} (Dev)" },
      "developmentClient": true,
      "distribution": "internal",
      "ios": { "simulator": true },
      "channel": "development-simulator"
    },
    "preview": {
      "env": { "APP_NAME": "{{APP_NAME}} (Preview)" },
      "channel": "preview",
      "distribution": "internal"
    }
  },
  "submit": {
    "production": {
      "ios": {
        "ascAppId": "{{ASC_APP_ID}}"
      }
    }
  }
}
```

## .env.example

Generate from enabled services. Always include:

```bash
# Sentry (if enabled)
SENTRY_AUTH_TOKEN=
SENTRY_DSN=

# RevenueCat (if enabled)
REVENUECAT_API_KEY=

# EAS
EXPO_PUBLIC_EAS_PROJECT_ID=

# Supabase (if enabled)
SUPABASE_URL=
SUPABASE_ANON_KEY=
```

Ensure `.env`, `.env.local`, `.env.production` are in `.gitignore`.

## tsconfig.json

No library dependency — use as-is.

```json
{
  "extends": "expo/tsconfig.base",
  "compilerOptions": {
    "strict": true,
    "baseUrl": ".",
    "paths": {
      "@/*": ["src/*"],
      "@shared/*": ["src/shared/*"],
      "@features/*": ["src/features/*"],
      "@theme/*": ["src/theme/*"],
      "@i18n/*": ["src/i18n/*"]
    }
  },
  "include": [
    "**/*.ts",
    "**/*.tsx",
    ".expo/types/**/*.ts",
    "expo-env.d.ts",
    "nativewind-env.d.ts"
  ]
}
```

## babel.config.js

**Library**: `babel-preset-expo`, `nativewind` or `uniwind`
**Purpose**: Babel config with JSX source + Reanimated plugin
**Spec**:

- If NativeWind: Preset `babel-preset-expo` with `jsxImportSource: 'nativewind'`
- If UniWind: Preset `babel-preset-expo` (no jsxImportSource), add `react-native-worklets/plugin`
- Plugin: `react-native-reanimated/plugin` (must be last)

> Fetch `nativewind` or `uniwind` docs via Context7 for current babel config requirements.

**Fallback — NativeWind** (verify API):

```javascript
module.exports = function (api) {
  api.cache(true);
  return {
    presets: [["babel-preset-expo", { jsxImportSource: "nativewind" }]],
    plugins: ["react-native-reanimated/plugin"],
  };
};
```

**Fallback — UniWind** (verify API):

```javascript
module.exports = function (api) {
  api.cache(true);
  return {
    presets: ["babel-preset-expo"],
    plugins: ["react-native-worklets/plugin", "react-native-reanimated/plugin"],
  };
};
```

## metro.config.js

**Library**: `expo/metro-config`, `nativewind/metro` or `uniwind/metro`, optionally `@sentry/react-native/metro`
**Purpose**: Metro bundler config with styling lib + optional Sentry source maps
**Spec**:

- If NativeWind: wrap config with `withNativeWind`
- If UniWind: wrap config with `withUniwindConfig` — **must be outermost wrapper**
- With Sentry: use `getSentryExpoConfig` instead of `getDefaultConfig`

> Fetch `nativewind` or `uniwind` and `@sentry/react-native` docs via Context7 for current metro config API.

**Fallback — NativeWind** (verify API):

```javascript
const { getDefaultConfig } = require("expo/metro-config");
const { withNativeWind } = require("nativewind/metro");

const config = getDefaultConfig(__dirname);

module.exports = withNativeWind(config, { input: "./global.css" });
```

**Fallback — NativeWind + Sentry** (verify API):

```javascript
const { getSentryExpoConfig } = require("@sentry/react-native/metro");
const { withNativeWind } = require("nativewind/metro");

const config = getSentryExpoConfig(__dirname);

module.exports = withNativeWind(config, { input: "./global.css" });
```

**Fallback — UniWind** (verify API):

```javascript
const { getDefaultConfig } = require("expo/metro-config");
const { withUniwindConfig } = require("uniwind/metro");

const config = getDefaultConfig(__dirname);

module.exports = withUniwindConfig(config, {
  cssEntryFile: "./src/global.css",
  dtsFile: "./src/uniwind-types.d.ts",
});
```

**Fallback — UniWind + Sentry** (verify API — UniWind MUST be outermost):

```javascript
const { getSentryExpoConfig } = require("@sentry/react-native/metro");
const { withUniwindConfig } = require("uniwind/metro");

const config = getSentryExpoConfig(__dirname);

module.exports = withUniwindConfig(config, {
  cssEntryFile: "./src/global.css",
  dtsFile: "./src/uniwind-types.d.ts",
});
```

## tailwind.config.js (NativeWind only)

**Library**: `nativewind/preset`
**Purpose**: Tailwind 3 config with CSS variable-based colors
**Spec**:

- **Only for NativeWind** — UniWind does NOT use tailwind.config.js (theme is in CSS)
- Content: `src/**/*.{js,jsx,ts,tsx}`
- Preset: `nativewind/preset`
- Extended fontSize with lineHeight
- Colors via CSS variables (`rgb(var(--color-x) / <alpha-value>)`)

> Fetch `nativewind` docs via Context7 for current preset/config API.

**Fallback** (verify API):

```javascript
/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./src/**/*.{js,jsx,ts,tsx}"],
  presets: [require("nativewind/preset")],
  theme: {
    extend: {
      fontSize: {
        xs: ["12px", { lineHeight: "17px" }],
        sm: ["14px", { lineHeight: "20px" }],
        base: ["16px", { lineHeight: "24px" }],
        lg: ["18px", { lineHeight: "26px" }],
        xl: ["20px", { lineHeight: "28px" }],
        "2xl": ["24px", { lineHeight: "30px" }],
        "3xl": ["30px", { lineHeight: "36px" }],
        "4xl": ["36px", { lineHeight: "43px" }],
      },
      colors: {
        primary: {
          DEFAULT: "rgb(var(--color-primary) / <alpha-value>)",
          light: "rgb(var(--color-primary-light) / <alpha-value>)",
          dark: "rgb(var(--color-primary-dark) / <alpha-value>)",
        },
        secondary: "rgb(var(--color-secondary) / <alpha-value>)",
        accent: "rgb(var(--color-accent) / <alpha-value>)",
        background: "rgb(var(--color-background) / <alpha-value>)",
        surface: {
          DEFAULT: "rgb(var(--color-surface) / <alpha-value>)",
          elevated: "rgb(var(--color-surface-elevated) / <alpha-value>)",
        },
        text: {
          DEFAULT: "rgb(var(--color-text) / <alpha-value>)",
          secondary: "rgb(var(--color-text-secondary) / <alpha-value>)",
          tertiary: "rgb(var(--color-text-tertiary) / <alpha-value>)",
        },
        border: "rgb(var(--color-border) / <alpha-value>)",
        success: "rgb(var(--color-success) / <alpha-value>)",
        warning: "rgb(var(--color-warning) / <alpha-value>)",
        error: "rgb(var(--color-error) / <alpha-value>)",
        info: "rgb(var(--color-info) / <alpha-value>)",
      },
    },
  },
  plugins: [],
};
```

## global.css

Replace placeholders with DESIGN.md values. Structure differs between NativeWind and UniWind.

**Fallback — NativeWind** (Tailwind 3):

```css
@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  :root {
    --color-primary: {{PRIMARY_RGB}};
    --color-primary-light: {{PRIMARY_LIGHT_RGB}};
    --color-primary-dark: {{PRIMARY_DARK_RGB}};
    --color-secondary: {{SECONDARY_RGB}};
    --color-accent: {{ACCENT_RGB}};
    --color-background: {{BACKGROUND_RGB}};
    --color-surface: {{SURFACE_RGB}};
    --color-surface-elevated: {{SURFACE_ELEVATED_RGB}};
    --color-text: {{TEXT_RGB}};
    --color-text-secondary: {{TEXT_SECONDARY_RGB}};
    --color-text-tertiary: {{TEXT_TERTIARY_RGB}};
    --color-border: {{BORDER_RGB}};
    --color-success: {{SUCCESS_RGB}};
    --color-warning: {{WARNING_RGB}};
    --color-error: {{ERROR_RGB}};
    --color-info: {{INFO_RGB}};
  }

  .dark {
    --color-background: {{DARK_BACKGROUND_RGB}};
    --color-surface: {{DARK_SURFACE_RGB}};
    --color-surface-elevated: {{DARK_SURFACE_ELEVATED_RGB}};
    --color-text: {{DARK_TEXT_RGB}};
    --color-text-secondary: {{DARK_TEXT_SECONDARY_RGB}};
    --color-text-tertiary: {{DARK_TEXT_TERTIARY_RGB}};
    --color-border: {{DARK_BORDER_RGB}};
  }
}
```

**Fallback — UniWind** (Tailwind 4, CSS-based theming):

> Fetch `uniwind` docs via Context7 for current theming API (`@layer theme`, `@variant`).

```css
@import "tailwindcss";
@import "uniwind";

@layer theme {
  :root {
    @variant light {
      --color-primary: {{PRIMARY_HEX}};
      --color-primary-light: {{PRIMARY_LIGHT_HEX}};
      --color-primary-dark: {{PRIMARY_DARK_HEX}};
      --color-secondary: {{SECONDARY_HEX}};
      --color-accent: {{ACCENT_HEX}};
      --color-background: {{BACKGROUND_HEX}};
      --color-surface: {{SURFACE_HEX}};
      --color-surface-elevated: {{SURFACE_ELEVATED_HEX}};
      --color-text: {{TEXT_HEX}};
      --color-text-secondary: {{TEXT_SECONDARY_HEX}};
      --color-text-tertiary: {{TEXT_TERTIARY_HEX}};
      --color-border: {{BORDER_HEX}};
      --color-success: {{SUCCESS_HEX}};
      --color-warning: {{WARNING_HEX}};
      --color-error: {{ERROR_HEX}};
      --color-info: {{INFO_HEX}};
    }

    @variant dark {
      --color-background: {{DARK_BACKGROUND_HEX}};
      --color-surface: {{DARK_SURFACE_HEX}};
      --color-surface-elevated: {{DARK_SURFACE_ELEVATED_HEX}};
      --color-text: {{DARK_TEXT_HEX}};
      --color-text-secondary: {{DARK_TEXT_SECONDARY_HEX}};
      --color-text-tertiary: {{DARK_TEXT_TERTIARY_HEX}};
      --color-border: {{DARK_BORDER_HEX}};
    }
  }
}
```

## Type definitions

**If NativeWind** — create `nativewind-env.d.ts`:

```typescript
/// <reference types="nativewind/types" />
```

**If UniWind** — auto-generated via `dtsFile` option in metro.config.js. No manual file needed.

## .prettierrc

```json
{
  "semi": true,
  "singleQuote": true,
  "trailingComma": "all",
  "printWidth": 100,
  "tabWidth": 2
}
```

## eslint.config.js

**Library**: `typescript-eslint`, `eslint-plugin-react`, `eslint-plugin-react-hooks`, `eslint-config-prettier`
**Purpose**: ESLint flat config
**Spec**:

- Flat config format (ESLint 9+)
- TS strict: no unused vars (except `_` prefix), no `any`, explicit return types (allow expressions)
- React hooks rules
- Prettier compat

> Fetch `typescript-eslint` docs via Context7 for current flat config API.

**Fallback** (verify API):

```javascript
const js = require("@eslint/js");
const tseslint = require("typescript-eslint");
const reactPlugin = require("eslint-plugin-react");
const reactHooksPlugin = require("eslint-plugin-react-hooks");
const prettierConfig = require("eslint-config-prettier");

module.exports = [
  js.configs.recommended,
  ...tseslint.configs.recommended,
  prettierConfig,
  {
    files: ["**/*.{ts,tsx}"],
    plugins: {
      react: reactPlugin,
      "react-hooks": reactHooksPlugin,
    },
    rules: {
      "react/react-in-jsx-scope": "off",
      "react-hooks/rules-of-hooks": "error",
      "react-hooks/exhaustive-deps": "warn",
      "@typescript-eslint/no-unused-vars": [
        "error",
        { argsIgnorePattern: "^_" },
      ],
      "@typescript-eslint/no-explicit-any": "error",
      "@typescript-eslint/explicit-function-return-type": [
        "warn",
        {
          allowExpressions: true,
          allowTypedFunctionExpressions: true,
        },
      ],
    },
    settings: {
      react: {
        version: "detect",
      },
    },
  },
  {
    ignores: [
      "node_modules/",
      ".expo/",
      "babel.config.js",
      "metro.config.js",
      "tailwind.config.js",
      "vitest.config.ts",
      "eslint.config.js",
      "commitlint.config.js",
    ],
  },
];
```

## vitest.config.ts

No library dependency for config structure — use as-is.

```typescript
import { defineConfig } from "vitest/config";
import path from "path";

export default defineConfig({
  resolve: {
    alias: {
      "@": path.resolve(__dirname, "src"),
      "@shared": path.resolve(__dirname, "src/shared"),
      "@features": path.resolve(__dirname, "src/features"),
      "@theme": path.resolve(__dirname, "src/theme"),
      "@i18n": path.resolve(__dirname, "src/i18n"),
    },
  },
  test: {
    globals: true,
    setupFiles: ["./vitest.setup.ts"],
    include: ["src/**/*.test.{ts,tsx}"],
    coverage: {
      include: ["src/**/*.{ts,tsx}"],
      exclude: ["src/**/*.d.ts", "src/app/**/_layout.tsx"],
    },
  },
});
```

## vitest.setup.ts

**Libraries**: `react-native-reanimated`, `expo-haptics`, `expo-font`, `expo-splash-screen`, `expo-router`, `@lodev09/react-native-true-sheet`, and conditionally others
**Purpose**: Mock all native modules for Vitest
**Spec**:

- Mock reanimated: animated components, hooks, animation functions, entering animations
- Mock expo-haptics, expo-font, expo-splash-screen, expo-router, TrueSheet
- Conditional mocks for: expo-sqlite, expo-notifications, react-native-purchases, expo-clipboard

> Fetch `react-native-reanimated` docs via Context7 before generating. Mock shape must match current API exports — this breaks often between major versions.

**Fallback** (verify API — reanimated v4 format, may need update):

```typescript
import { vi } from "vitest";

vi.mock("react-native-reanimated", () => {
  const { View, Text, Image, ScrollView, FlatList } = require("react-native");
  const animEntry = () => ({
    duration: vi.fn().mockReturnThis(),
    delay: vi.fn().mockReturnThis(),
  });
  return {
    __esModule: true,
    default: {
      call: vi.fn(),
      createAnimatedComponent: (c: unknown) => c,
      View,
      Text,
      Image,
      ScrollView,
      FlatList,
    },
    useSharedValue: vi.fn((v: unknown) => ({ value: v })),
    useAnimatedStyle: vi.fn(() => ({})),
    useAnimatedScrollHandler: vi.fn(() => vi.fn()),
    withSpring: vi.fn((v: unknown) => v),
    withTiming: vi.fn((v: unknown) => v),
    withRepeat: vi.fn((v: unknown) => v),
    withSequence: vi.fn((...args: unknown[]) => args[0]),
    interpolate: vi.fn((v: unknown) => v),
    interpolateColor: vi.fn(() => "#000"),
    Extrapolation: { CLAMP: "clamp" },
    FadeIn: animEntry(),
    FadeInDown: animEntry(),
    FadeOut: animEntry(),
    SlideInDown: animEntry(),
    SlideOutDown: animEntry(),
    Easing: { bezier: vi.fn() },
    createAnimatedComponent: (c: unknown) => c,
  };
});

vi.mock("react-native-worklets", () => ({}));

vi.mock("expo-haptics", () => ({
  impactAsync: vi.fn(),
  notificationAsync: vi.fn(),
  selectionAsync: vi.fn(),
  ImpactFeedbackStyle: { Light: "light", Medium: "medium", Heavy: "heavy" },
  NotificationFeedbackType: {
    Success: "success",
    Warning: "warning",
    Error: "error",
  },
}));

vi.mock("expo-font", () => ({
  useFonts: () => [true, null],
  isLoaded: () => true,
}));

vi.mock("expo-splash-screen", () => ({
  preventAutoHideAsync: vi.fn(),
  hideAsync: vi.fn(),
}));

vi.mock("expo-router", () => ({
  useRouter: () => ({ push: vi.fn(), back: vi.fn(), replace: vi.fn() }),
  useLocalSearchParams: () => ({}),
  useSegments: () => [],
  Link: "Link",
  Stack: { Screen: "Screen" },
  Tabs: { Screen: "Screen" },
}));

vi.mock("@lodev09/react-native-true-sheet", () => {
  const { forwardRef } = require("react");
  const { View } = require("react-native");
  return {
    TrueSheet: forwardRef(
      (props: { children: React.ReactNode }, _ref: unknown) => View(props),
    ),
  };
});

// If expo-sqlite:
// vi.mock('expo-sqlite', () => ({
//   openDatabaseSync: vi.fn(),
//   useSQLiteContext: vi.fn(),
//   SQLiteProvider: ({ children }: { children: React.ReactNode }) => children,
// }));

// If expo-notifications:
// vi.mock('expo-notifications', () => ({
//   requestPermissionsAsync: vi.fn().mockResolvedValue({ status: 'granted' }),
//   getPermissionsAsync: vi.fn().mockResolvedValue({ status: 'granted' }),
//   setNotificationHandler: vi.fn(),
//   scheduleNotificationAsync: vi.fn().mockResolvedValue('mock-id'),
//   cancelScheduledNotificationAsync: vi.fn().mockResolvedValue(undefined),
//   SchedulableTriggerInputTypes: { TIME_INTERVAL: 'timeInterval' },
// }));

// If RevenueCat:
// vi.mock('react-native-purchases', () => ({
//   configure: vi.fn(),
//   getCustomerInfo: vi.fn().mockResolvedValue({ entitlements: { active: {} } }),
//   getOfferings: vi.fn().mockResolvedValue({ current: null }),
//   purchasePackage: vi.fn(),
//   restorePurchases: vi.fn().mockResolvedValue({ entitlements: { active: {} } }),
// }));

// If clipboard:
// vi.mock('expo-clipboard', () => ({
//   setStringAsync: vi.fn(),
//   getStringAsync: vi.fn().mockResolvedValue(''),
// }));
```

## commitlint.config.js

```javascript
module.exports = {
  extends: ["@commitlint/config-conventional"],
};
```

## .husky/pre-commit

```bash
npx lint-staged
```

## .husky/commit-msg

```bash
npx --no -- commitlint --edit ${1}
```

## .gitignore

```
node_modules/
.expo/
dist/
*.jks
*.p8
*.p12
*.key
*.mobileprovision
*.orig.*
web-build/
.env
.env.local
.env.production
coverage/
*.tsbuildinfo
```

## lint-staged (in package.json)

```json
{
  "lint-staged": {
    "*.{ts,tsx}": ["eslint --fix", "prettier --write"],
    "*.{json,md,css}": ["prettier --write"]
  }
}
```

## Placeholder Assets

```bash
mkdir -p assets
python3 -c "
from PIL import Image
for name, size in [('icon', 1024), ('splash-icon', 200), ('adaptive-icon', 200), ('favicon', 48)]:
    img = Image.new('RGB', (size, size), '#FFFFFF')
    img.save(f'assets/{name}.png')
"
```
