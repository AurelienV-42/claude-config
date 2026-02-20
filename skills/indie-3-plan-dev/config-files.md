# Config Files

All config files to generate. Replace `{{placeholders}}` with actual values.

## app.config.ts

```typescript
import { ExpoConfig, ConfigContext } from 'expo/config';

export default ({ config }: ConfigContext): ExpoConfig => ({
  ...config,
  name: '{{APP_NAME}}',
  slug: '{{APP_SLUG}}',
  version: '1.0.0',
  orientation: 'portrait',
  icon: './assets/icon.png',
  userInterfaceStyle: 'automatic',
  newArchEnabled: true,
  scheme: '{{APP_SLUG}}',
  splash: {
    image: './assets/splash-icon.png',
    resizeMode: 'contain',
    backgroundColor: '{{BACKGROUND_COLOR}}',
  },
  ios: {
    supportsTablet: false,
    bundleIdentifier: '{{BUNDLE_ID}}',
    infoPlist: {
      ITSAppUsesNonExemptEncryption: false,
    },
  },
  android: {
    adaptiveIcon: {
      foregroundImage: './assets/adaptive-icon.png',
      backgroundColor: '{{BACKGROUND_COLOR}}',
    },
    package: '{{BUNDLE_ID}}',
  },
  web: {
    favicon: './assets/favicon.png',
  },
  plugins: [
    'expo-router',
    'expo-secure-store',
    'expo-localization',
    'expo-font',
    // If SQLite:
    // 'expo-sqlite',
    // If Sentry (always active, not commented — use placeholders):
    // ['@sentry/react-native/expo', {
    //   url: 'https://sentry.io/',
    //   project: '{{SENTRY_PROJECT}}',
    //   organization: '{{SENTRY_ORG}}',
    // }],
    // If notifications:
    // ['expo-notifications', { sounds: [] }],
    // If image-picker (always use app-specific permission strings from BUSINESS.md):
    // ['expo-image-picker', {
    //   photosPermission: 'Choose a photo from your library to [app-specific reason].',
    //   cameraPermission: 'Take a photo of [app-specific subject] to [app-specific reason].',
    //   microphonePermission: false,
    // }],
  ],
  experiments: {
    typedRoutes: true,
  },
  extra: {
    eas: {
      projectId: '{{EAS_PROJECT_ID}}',
    },
  },
  // If expo-updates:
  // updates: {
  //   url: 'https://u.expo.dev/{{EAS_PROJECT_ID}}',
  // },
  // runtimeVersion: {
  //   policy: 'appVersion',
  // },
});
```

## eas.json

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

```json
{
  "extends": "expo/tsconfig.base",
  "compilerOptions": {
    "strict": true,
    "baseUrl": ".",
    "paths": {
      "src/*": ["src/*"]
    }
  },
  "include": ["**/*.ts", "**/*.tsx", ".expo/types/**/*.ts", "expo-env.d.ts", "nativewind-env.d.ts"]
}
```

## babel.config.js

```javascript
module.exports = function (api) {
  api.cache(true);
  return {
    presets: [['babel-preset-expo', { jsxImportSource: 'nativewind' }]],
    plugins: ['react-native-reanimated/plugin'],
  };
};
```

## metro.config.js

### Default (no Sentry)

```javascript
const { getDefaultConfig } = require('expo/metro-config');
const { withNativeWind } = require('nativewind/metro');

const config = getDefaultConfig(__dirname);

module.exports = withNativeWind(config, { input: './global.css' });
```

### With Sentry

```javascript
const { getSentryExpoConfig } = require('@sentry/react-native/metro');
const { withNativeWind } = require('nativewind/metro');

const config = getSentryExpoConfig(__dirname);

module.exports = withNativeWind(config, { input: './global.css' });
```

## tailwind.config.js

```javascript
/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ['./src/**/*.{js,jsx,ts,tsx}'],
  presets: [require('nativewind/preset')],
  theme: {
    extend: {
      fontSize: {
        xs:   ['12px', { lineHeight: '17px' }],   // 1.4x
        sm:   ['14px', { lineHeight: '20px' }],   // 1.43x
        base: ['16px', { lineHeight: '24px' }],   // 1.5x
        lg:   ['18px', { lineHeight: '26px' }],   // 1.44x
        xl:   ['20px', { lineHeight: '28px' }],   // 1.4x
        '2xl': ['24px', { lineHeight: '30px' }],  // 1.25x
        '3xl': ['30px', { lineHeight: '36px' }],  // 1.2x
        '4xl': ['36px', { lineHeight: '43px' }],  // 1.2x
      },
      colors: {
        // CSS variable-based colors — supports alpha: bg-primary/50
        primary: {
          DEFAULT: 'rgb(var(--color-primary) / <alpha-value>)',
          light: 'rgb(var(--color-primary-light) / <alpha-value>)',
          dark: 'rgb(var(--color-primary-dark) / <alpha-value>)',
        },
        secondary: 'rgb(var(--color-secondary) / <alpha-value>)',
        accent: 'rgb(var(--color-accent) / <alpha-value>)',
        background: 'rgb(var(--color-background) / <alpha-value>)',
        surface: {
          DEFAULT: 'rgb(var(--color-surface) / <alpha-value>)',
          elevated: 'rgb(var(--color-surface-elevated) / <alpha-value>)',
        },
        text: {
          DEFAULT: 'rgb(var(--color-text) / <alpha-value>)',
          secondary: 'rgb(var(--color-text-secondary) / <alpha-value>)',
          tertiary: 'rgb(var(--color-text-tertiary) / <alpha-value>)',
        },
        border: 'rgb(var(--color-border) / <alpha-value>)',
        success: 'rgb(var(--color-success) / <alpha-value>)',
        warning: 'rgb(var(--color-warning) / <alpha-value>)',
        error: 'rgb(var(--color-error) / <alpha-value>)',
        info: 'rgb(var(--color-info) / <alpha-value>)',
      },
    },
  },
  plugins: [],
};
```

## global.css

```css
@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  :root {
    /* From DESIGN.md — use RGB triplets for alpha support */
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

## nativewind-env.d.ts

```typescript
/// <reference types="nativewind/types" />
```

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

```javascript
const js = require('@eslint/js');
const tseslint = require('typescript-eslint');
const reactPlugin = require('eslint-plugin-react');
const reactHooksPlugin = require('eslint-plugin-react-hooks');
const prettierConfig = require('eslint-config-prettier');

module.exports = [
  js.configs.recommended,
  ...tseslint.configs.recommended,
  prettierConfig,
  {
    files: ['**/*.{ts,tsx}'],
    plugins: {
      react: reactPlugin,
      'react-hooks': reactHooksPlugin,
    },
    rules: {
      'react/react-in-jsx-scope': 'off',
      'react-hooks/rules-of-hooks': 'error',
      'react-hooks/exhaustive-deps': 'warn',
      '@typescript-eslint/no-unused-vars': ['error', { argsIgnorePattern: '^_' }],
      '@typescript-eslint/no-explicit-any': 'error',
      '@typescript-eslint/explicit-function-return-type': ['warn', {
        allowExpressions: true,
        allowTypedFunctionExpressions: true,
      }],
    },
    settings: {
      react: {
        version: 'detect',
      },
    },
  },
  {
    ignores: ['node_modules/', '.expo/', 'babel.config.js', 'metro.config.js', 'tailwind.config.js', 'jest.config.js', 'eslint.config.js', 'commitlint.config.js'],
  },
];
```

## jest.config.js

```javascript
module.exports = {
  preset: 'jest-expo',
  setupFilesAfterSetup: ['./jest.setup.ts'],
  transformIgnorePatterns: [
    'node_modules/(?!((jest-)?react-native|@react-native(-community)?)|expo(nent)?|@expo(nent)?/.*|@expo-google-fonts/.*|react-navigation|@react-navigation/.*|@sentry/react-native|native-base|react-native-svg|nativewind|react-native-reanimated|@lodev09/react-native-true-sheet|sonner-native)',
  ],
  moduleNameMapper: {
    '^src/(.*)$': '<rootDir>/src/$1',
  },
  collectCoverageFrom: [
    'src/**/*.{ts,tsx}',
    '!src/**/*.d.ts',
    '!src/app/**/_layout.tsx',
  ],
};
```

## jest.setup.ts

Reanimated v4 compatible. Must include ALL animation entries used in components.

```typescript
jest.mock('react-native-reanimated', () => {
  const { View, Text, Image, ScrollView, FlatList } = require('react-native');
  const animEntry = () => ({
    duration: jest.fn().mockReturnThis(),
    delay: jest.fn().mockReturnThis(),
  });
  return {
    __esModule: true,
    default: {
      call: jest.fn(),
      createAnimatedComponent: (c: unknown) => c,
      View,
      Text,
      Image,
      ScrollView,
      FlatList,
    },
    useSharedValue: jest.fn((v: unknown) => ({ value: v })),
    useAnimatedStyle: jest.fn(() => ({})),
    useAnimatedScrollHandler: jest.fn(() => jest.fn()),
    withSpring: jest.fn((v: unknown) => v),
    withTiming: jest.fn((v: unknown) => v),
    withRepeat: jest.fn((v: unknown) => v),
    withSequence: jest.fn((...args: unknown[]) => args[0]),
    interpolate: jest.fn((v: unknown) => v),
    interpolateColor: jest.fn(() => '#000'),
    Extrapolation: { CLAMP: 'clamp' },
    FadeIn: animEntry(),
    FadeInDown: animEntry(),
    FadeOut: animEntry(),
    SlideInDown: animEntry(),
    SlideOutDown: animEntry(),
    Easing: { bezier: jest.fn() },
    createAnimatedComponent: (c: unknown) => c,
  };
});

jest.mock('react-native-worklets', () => ({}));

jest.mock('expo-haptics', () => ({
  impactAsync: jest.fn(),
  notificationAsync: jest.fn(),
  selectionAsync: jest.fn(),
  ImpactFeedbackStyle: { Light: 'light', Medium: 'medium', Heavy: 'heavy' },
  NotificationFeedbackType: { Success: 'success', Warning: 'warning', Error: 'error' },
}));

jest.mock('expo-font', () => ({
  useFonts: () => [true, null],
  isLoaded: () => true,
}));

jest.mock('expo-splash-screen', () => ({
  preventAutoHideAsync: jest.fn(),
  hideAsync: jest.fn(),
}));

jest.mock('expo-router', () => ({
  useRouter: () => ({ push: jest.fn(), back: jest.fn(), replace: jest.fn() }),
  useLocalSearchParams: () => ({}),
  useSegments: () => [],
  Link: 'Link',
  Stack: { Screen: 'Screen' },
  Tabs: { Screen: 'Screen' },
}));

jest.mock('@lodev09/react-native-true-sheet', () => {
  const { forwardRef } = require('react');
  const { View } = require('react-native');
  return {
    TrueSheet: forwardRef((props: { children: React.ReactNode }, _ref: unknown) => View(props)),
  };
});

// If expo-sqlite:
// jest.mock('expo-sqlite', () => ({
//   openDatabaseSync: jest.fn(),
//   useSQLiteContext: jest.fn(),
//   SQLiteProvider: ({ children }: { children: React.ReactNode }) => children,
// }));

// If expo-notifications:
// jest.mock('expo-notifications', () => ({
//   requestPermissionsAsync: jest.fn().mockResolvedValue({ status: 'granted' }),
//   getPermissionsAsync: jest.fn().mockResolvedValue({ status: 'granted' }),
//   setNotificationHandler: jest.fn(),
//   scheduleNotificationAsync: jest.fn().mockResolvedValue('mock-id'),
//   cancelScheduledNotificationAsync: jest.fn().mockResolvedValue(undefined),
//   SchedulableTriggerInputTypes: { TIME_INTERVAL: 'timeInterval' },
// }));

// If RevenueCat:
// jest.mock('react-native-purchases', () => ({
//   configure: jest.fn(),
//   getCustomerInfo: jest.fn().mockResolvedValue({ entitlements: { active: {} } }),
//   getOfferings: jest.fn().mockResolvedValue({ current: null }),
//   purchasePackage: jest.fn(),
//   restorePurchases: jest.fn().mockResolvedValue({ entitlements: { active: {} } }),
// }));

// If clipboard:
// jest.mock('expo-clipboard', () => ({
//   setStringAsync: jest.fn(),
//   getStringAsync: jest.fn().mockResolvedValue(''),
// }));

// If @react-native-community/slider:
// jest.mock('@react-native-community/slider', () => 'Slider');
```

## commitlint.config.js

```javascript
module.exports = {
  extends: ['@commitlint/config-conventional'],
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

During scaffold, create minimal placeholder PNG images to prevent launch warnings:

```bash
# Generate 1024x1024 icon, 200x200 splash-icon, 200x200 adaptive-icon, 48x48 favicon
# Use Python PIL or any tool available. Even solid-color PNGs are fine.
python3 -c "
from PIL import Image
for name, size in [('icon', 1024), ('splash-icon', 200), ('adaptive-icon', 200), ('favicon', 48)]:
    img = Image.new('RGB', (size, size), '#FFFFFF')
    img.save(f'assets/{name}.png')
"
```
