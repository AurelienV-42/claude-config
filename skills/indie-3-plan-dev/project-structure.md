# Project Structure

Folder structure and layout templates for Expo Router projects.

**Before generating layouts and screen templates, fetch relevant library docs via Context7.** Use specs as requirements, fallback code if API unchanged.

## Full Structure

```
.
├── .husky/
│   ├── pre-commit
│   └── commit-msg
├── .ralph/
│   ├── PROMPT.md
│   ├── AGENT.md
│   ├── fix_plan.md
│   └── specs/
│       ├── supabase-migration.sql
│       └── requirements.md
├── assets/
│   ├── icon.png
│   ├── splash-icon.png
│   ├── adaptive-icon.png
│   └── favicon.png
├── docs/
│   └── legal/
│       ├── en/
│       │   ├── privacy-policy.md
│       │   └── terms.md
│       └── fr/
│           ├── privacy-policy.md
│           └── terms.md
├── src/
│   ├── app/
│   │   ├── _layout.tsx
│   │   ├── index.tsx              # Redirect to main or auth
│   │   ├── (auth)/                # If auth
│   │   │   ├── _layout.tsx
│   │   │   ├── login.tsx
│   │   │   ├── register.tsx
│   │   │   └── forgot-password.tsx
│   │   ├── (tabs)/                # If tabs in BUSINESS.md
│   │   │   ├── _layout.tsx
│   │   │   └── [tab-screens].tsx
│   │   ├── settings.tsx           # Stack screen
│   │   ├── history.tsx            # Stack screen
│   │   └── (modals)/              # Full-page flows only
│   │       ├── _layout.tsx
│   │       └── paywall.tsx
│   ├── components/
│   │   ├── ui/
│   │   │   ├── button.tsx                      # Press animation + loading
│   │   │   ├── card.tsx
│   │   │   ├── text-input.tsx                  # Android platform fixes
│   │   │   ├── bottom-sheet.tsx                # TrueSheet wrapper
│   │   │   ├── back-button.tsx                 # ChevronLeft for stack screens
│   │   │   ├── close-button.tsx                # X for modals
│   │   │   ├── circular-loader.tsx             # SVG spinner for buttons
│   │   │   ├── animated-header-scrollview.tsx  # iOS-style collapsing header
│   │   │   └── connectivity-banners.tsx        # If backend (NetInfo)
│   │   └── [feature-name]/
│   │       └── [component].tsx
│   ├── hooks/
│   │   ├── use-ota-update.ts      # If expo-updates
│   │   ├── use-force-update.ts    # If force update
│   │   └── [entity]/
│   │       └── use-[entity].ts    # TanStack Query hooks
│   ├── lib/
│   │   ├── cn.ts                  # clsx wrapper for className
│   │   ├── haptics.ts
│   │   ├── toast.ts               # sonner-native wrapper
│   │   ├── logger.ts
│   │   ├── env.ts
│   │   ├── error-mapper.ts
│   │   ├── config.ts
│   │   ├── notifications.ts       # If notifications
│   │   ├── supabase.ts            # If Supabase
│   │   ├── query-client.ts        # If Supabase
│   │   ├── sentry.ts              # If Sentry
│   │   ├── i18n.ts                # If i18n
│   │   ├── revenue-cat.ts         # If RevenueCat
│   │   ├── pro-gate.ts            # If RevenueCat
│   │   └── version.ts             # If force update
│   ├── locales/
│   │   ├── en.json
│   │   └── fr.json
│   ├── services/
│   │   ├── auth-service.ts        # If auth
│   │   └── [entity]-service.ts
│   ├── stores/
│   │   ├── auth-store.ts          # If auth
│   │   └── pro-store.ts           # If RevenueCat
│   ├── theme/
│   │   └── tokens.ts
│   └── types/
│       ├── database.ts            # Supabase generated types
│       └── [entity].ts
├── .env.example
├── app.config.ts
├── babel.config.js
├── CLAUDE.md
├── commitlint.config.js
├── eas.json
├── eslint.config.js
├── global.css
├── vitest.config.ts
├── vitest.setup.ts
├── metro.config.js
├── nativewind-env.d.ts
├── package.json
├── tailwind.config.js
└── tsconfig.json
```

## Layout Templates

### Root Layout (`src/app/_layout.tsx`)

**Libraries**: `expo-router`, `sonner-native`, `react-native-gesture-handler`, `react-native-safe-area-context`, optionally `@tanstack/react-query`, `@sentry/react-native`
**Purpose**: App root — providers, status bar, navigation stack, toaster
**Spec**:

- Wrap in `GestureHandlerRootView` + `SafeAreaProvider`
- If Supabase: `QueryClientProvider`
- If Sentry: export with `Sentry.wrap(RootLayout)`, call `initSentry()` in useEffect
- If RevenueCat: call `initRevenueCat()` in useEffect
- Toaster from `sonner-native`
- If backend: `<ConnectivityBanners />`
- Stack with modals group (`presentation: 'modal'`, `gestureEnabled: false`)
- Import `global.css` and `@/lib/i18n`

> Fetch `expo-router`, `sonner-native`, and `react-native-gesture-handler` docs via Context7 before generating.

**Fallback** (verify API):

```typescript
import { useEffect } from 'react';
import { Stack } from 'expo-router';
import { StatusBar } from 'expo-status-bar';
import { GestureHandlerRootView } from 'react-native-gesture-handler';
import { SafeAreaProvider } from 'react-native-safe-area-context';
import { Toaster } from 'sonner-native';
// If Supabase:
// import { QueryClientProvider } from '@tanstack/react-query';
// import { queryClient } from '@/lib/query-client';
// If Sentry:
// import { Sentry } from '@/lib/sentry';
// import { initSentry } from '@/lib/sentry';
// If RevenueCat:
// import { initRevenueCat } from '@/lib/revenue-cat';
// If backend:
// import { ConnectivityBanners } from '@/components/ui/connectivity-banners';
import '@/lib/i18n';
import '../../global.css';

function RootLayout(): React.ReactElement {
  useEffect(() => {
    // initSentry();
    // initRevenueCat();
  }, []);

  return (
    <GestureHandlerRootView style={{ flex: 1 }}>
      <SafeAreaProvider>
        {/* If Supabase: <QueryClientProvider client={queryClient}> */}
        <StatusBar style="light" />
        <Stack screenOptions={{ headerShown: false }}>
          {/* <Stack.Screen name="(auth)" /> */}
          {/* <Stack.Screen name="(tabs)" /> */}
          <Stack.Screen
            name="(modals)"
            options={{ presentation: 'modal', headerShown: false, gestureEnabled: false }}
          />
        </Stack>
        <Toaster />
        {/* If backend: <ConnectivityBanners /> */}
        {/* If Supabase: </QueryClientProvider> */}
      </SafeAreaProvider>
    </GestureHandlerRootView>
  );
}

// If Sentry:
// export default Sentry.wrap(RootLayout);
// Otherwise:
export default RootLayout;
```

### Auth Layout (`src/app/(auth)/_layout.tsx`)

**Library**: `expo-router`
**Spec**: Stack with no headers, transparent background

> Fetch `expo-router` docs via Context7 before generating.

**Fallback** (verify API):

```typescript
import { Stack } from 'expo-router';

export default function AuthLayout(): React.ReactElement {
  return (
    <Stack
      screenOptions={{
        headerShown: false,
        contentStyle: { backgroundColor: 'transparent' },
      }}
    />
  );
}
```

### Tab Layout (`src/app/(tabs)/_layout.tsx`)

**Libraries**: `expo-router`, `lucide-react-native`
**Spec**:

- Tabs with icons from lucide-react-native
- Colors from `@/theme/tokens`
- Tab names from BUSINESS.md

> Fetch `expo-router` docs via Context7 before generating.

**Fallback** (verify API):

```typescript
import { Tabs } from 'expo-router';
import { {{icons}} } from 'lucide-react-native';
import { colors } from '@/theme/tokens';

export default function TabLayout(): React.ReactElement {
  return (
    <Tabs
      screenOptions={{
        headerShown: false,
        tabBarActiveTintColor: colors.primary,
        tabBarInactiveTintColor: colors.textTertiary,
        tabBarStyle: {
          backgroundColor: colors.surface,
          borderTopColor: colors.border,
        },
      }}
    >
      <Tabs.Screen
        name="index"
        options={{
          title: '{{Tab1Name}}',
          tabBarIcon: ({ color, size }) => <{{Icon1}} color={color} size={size} />,
        }}
      />
      {/* Repeat for each tab from BUSINESS.md */}
    </Tabs>
  );
}
```

### Modal Layout (`src/app/(modals)/_layout.tsx`)

**Library**: `expo-router`
**Spec**: Stack with modal presentation, gesture disabled, transparent background

**Fallback** (verify API):

```typescript
import { Stack } from 'expo-router';

export default function ModalLayout(): React.ReactElement {
  return (
    <Stack
      screenOptions={{
        headerShown: false,
        presentation: 'modal',
        gestureEnabled: false,
        contentStyle: { backgroundColor: 'transparent' },
      }}
    />
  );
}
```

### Index Redirect (`src/app/index.tsx`)

**Library**: `expo-router`
**Spec**: Redirect to tabs (or auth if not logged in)

**Fallback** (verify API):

```typescript
import { Redirect } from 'expo-router';
// If auth:
// import { useAuthStore } from '@/stores/auth-store';

export default function Index(): React.ReactElement {
  // If auth:
  // const session = useAuthStore((s) => s.session);
  // if (!session) return <Redirect href="/(auth)/login" />;

  return <Redirect href="/(tabs)" />;
}
```

### Screen Template (stack screen)

**Spec**: SafeAreaView + BackButton + ScrollView, i18n for strings

```typescript
import { View, Text, ScrollView } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';
import { useTranslation } from 'react-i18next';
import { BackButton } from '@/components/ui/back-button';

export default function SettingsScreen(): React.ReactElement {
  const { t } = useTranslation();

  return (
    <SafeAreaView className="flex-1 bg-background">
      <View className="flex-row items-center px-4 pt-2 pb-4">
        <BackButton />
        <Text className="text-2xl font-bold text-text ml-2">{t('settings.title')}</Text>
      </View>
      <ScrollView className="flex-1 px-4">{/* Screen content */}</ScrollView>
    </SafeAreaView>
  );
}
```

### Modal Screen Template

**Spec**: SafeAreaView + CloseButton (top-right, z-10)

```typescript
import { View, Text } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';
import { useTranslation } from 'react-i18next';
import { CloseButton } from '@/components/ui/close-button';

export default function PaywallScreen(): React.ReactElement {
  const { t } = useTranslation();

  return (
    <SafeAreaView className="flex-1 bg-background">
      <View className="absolute top-4 right-4 z-10">
        <CloseButton />
      </View>
      {/* Modal content */}
    </SafeAreaView>
  );
}
```

## Store Templates

### Auth Store (if auth)

**Library**: `zustand`, `@supabase/supabase-js` (Session type)

> Fetch `zustand` and `@supabase/supabase-js` docs via Context7 before generating.

**Fallback** (verify API):

```typescript
import { create } from "zustand";
import { Session } from "@supabase/supabase-js";

interface AuthStore {
  session: Session | null;
  setSession: (session: Session | null) => void;
  isLoading: boolean;
  setIsLoading: (loading: boolean) => void;
}

export const useAuthStore = create<AuthStore>((set) => ({
  session: null,
  setSession: (session) => set({ session }),
  isLoading: true,
  setIsLoading: (isLoading) => set({ isLoading }),
}));
```

### Pro Store (if RevenueCat)

No external API dependency — use as-is.

```typescript
import { create } from "zustand";

interface ProStore {
  isPro: boolean;
  setIsPro: (value: boolean) => void;
}

export const useProStore = create<ProStore>((set) => ({
  isPro: false,
  setIsPro: (value) => set({ isPro: value }),
}));
```

## UI Component Templates

### BackButton (`src/components/ui/back-button.tsx`)

**Libraries**: `expo-router`, `lucide-react-native`
**Spec**: ChevronLeft icon, hitSlop={8}, calls router.back()

> Fetch `expo-router` and `lucide-react-native` docs via Context7 before generating.

**Fallback** (verify API):

```typescript
import { Pressable } from 'react-native';
import { useRouter } from 'expo-router';
import { ChevronLeft } from 'lucide-react-native';
import { colors } from '@/theme/tokens';

export function BackButton(): React.ReactElement {
  const router = useRouter();

  return (
    <Pressable onPress={() => router.back()} hitSlop={8} className="flex-row items-center">
      <ChevronLeft size={24} color={colors.text} />
    </Pressable>
  );
}
```

### CloseButton (`src/components/ui/close-button.tsx`)

**Libraries**: `expo-router`, `lucide-react-native`
**Spec**: X icon, hitSlop={8}, calls router.back()

**Fallback** (verify API):

```typescript
import { Pressable } from 'react-native';
import { useRouter } from 'expo-router';
import { X } from 'lucide-react-native';
import { colors } from '@/theme/tokens';

export function CloseButton(): React.ReactElement {
  const router = useRouter();

  return (
    <Pressable onPress={() => router.back()} hitSlop={8}>
      <X size={24} color={colors.text} />
    </Pressable>
  );
}
```

## i18n Templates

### en.json

Include paywall legal keys if payments enabled. Include connectivity keys if backend. No library dependency — use as-is.

```json
{
  "common": {
    "save": "Save",
    "cancel": "Cancel",
    "delete": "Delete",
    "edit": "Edit",
    "loading": "Loading...",
    "retry": "Retry",
    "done": "Done",
    "next": "Next",
    "back": "Back",
    "search": "Search",
    "noResults": "No results found"
  },
  "settings": {
    "title": "Settings",
    "account": "Account",
    "language": "Language",
    "notifications": "Notifications",
    "subscription": "Subscription",
    "privacy": "Privacy Policy",
    "terms": "Terms of Service",
    "support": "Support",
    "version": "Version"
  },
  "errors": {
    "generic": "Something went wrong. Please try again.",
    "invalidCredentials": "Invalid email or password.",
    "emailInUse": "This email is already registered.",
    "weakPassword": "Password must be at least 8 characters.",
    "userNotFound": "No account found with this email.",
    "tooManyRequests": "Too many attempts. Please try again later.",
    "offline": "You're offline. Please check your connection.",
    "timeout": "Request timed out. Please try again.",
    "storageQuota": "Storage is full. Please free some space."
  },
  "success": {
    "saved": "Saved successfully",
    "deleted": "Deleted successfully",
    "updated": "Updated successfully"
  },
  "paywall": {
    "title": "Pro",
    "headline": "Unlock Pro Features",
    "continue": "Continue",
    "restore": "Restore Purchases",
    "termsOfUse": "Terms of Use",
    "privacyPolicy": "Privacy Policy",
    "disclaimer": "Cancel anytime. Payment charged to iTunes account. Subscription auto-renews unless canceled at least 24h before end of period.",
    "restoreSuccess": "Purchases restored successfully",
    "restoreNone": "No purchases to restore",
    "monthly": "Monthly",
    "yearly": "Yearly",
    "perMonth": "/month",
    "save": "SAVE {{percent}}%",
    "equivalent": "~{{price}}/month"
  },
  "connectivity": {
    "noInternet": "No Internet",
    "serverUnavailable": "Server unavailable"
  },
  "update": {
    "available": "Update Available",
    "required": "Update Required",
    "message": "A new version is available.",
    "requiredMessage": "Please update to continue using the app.",
    "update": "Update Now",
    "later": "Later"
  }
}
```

### fr.json

Same structure, French translations.

## Legal Docs

Generate from BUSINESS.md context. Place in `docs/legal/{lang}/`.

### Privacy Policy

- App name, developer entity
- What data is collected (or "No data collected" for local-only)
- How data is stored (SQLite, iCloud, Supabase)
- Third-party SDKs (Sentry: crash data, RevenueCat: purchase data)
- Contact email

### Terms of Use

- Payment terms (lifetime, subscription, free tier)
- Cancellation/refund policy (Apple handles refunds)
- Usage restrictions
- Contact email

Format: Clean Markdown, no HTML.
