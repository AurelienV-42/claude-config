# Lib Files

All `src/lib/*.ts` files. Create conditionally based on user answers.

**Before generating any file below, fetch the library's current API via Context7.** Use the spec (purpose + must-haves) as requirements. Use the fallback code only if Context7 is unavailable or confirms the API is unchanged.

## Always Create

### cn.ts

No external API dependency — use as-is.

```typescript
import { clsx, type ClassValue } from "clsx";

export function cn(...inputs: ClassValue[]): string {
  return clsx(inputs);
}
```

### haptics.ts

**Library**: `expo-haptics`
**Purpose**: Typed wrappers for haptic feedback
**Spec**:

- Export: `impactLight`, `impactMedium`, `impactHeavy`, `notificationSuccess`, `notificationWarning`, `notificationError`, `selection`
- Each function calls the corresponding expo-haptics API

> Fetch `expo-haptics` docs via Context7 before generating.

**Fallback** (verify API):

```typescript
import * as Haptics from "expo-haptics";

export function impactLight(): void {
  Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Light);
}

export function impactMedium(): void {
  Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Medium);
}

export function impactHeavy(): void {
  Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Heavy);
}

export function notificationSuccess(): void {
  Haptics.notificationAsync(Haptics.NotificationFeedbackType.Success);
}

export function notificationWarning(): void {
  Haptics.notificationAsync(Haptics.NotificationFeedbackType.Warning);
}

export function notificationError(): void {
  Haptics.notificationAsync(Haptics.NotificationFeedbackType.Error);
}

export function selection(): void {
  Haptics.selectionAsync();
}
```

### toast.ts

**Library**: `sonner-native`
**Purpose**: Toast wrapper with haptic feedback
**Spec**:

- Export `showToast({ type, title, message })` where type is `'success' | 'error' | 'info'`
- Each type triggers matching haptic from `@/lib/haptics`
- Uses sonner-native's `toast[type]()` API

> Fetch `sonner-native` docs via Context7 before generating.

**Fallback** (verify API):

```typescript
import { toast } from "sonner-native";
import {
  notificationSuccess,
  notificationError,
  notificationWarning,
} from "@/lib/haptics";

type ToastType = "success" | "error" | "info";

interface ShowToastParams {
  type: ToastType;
  title: string;
  message?: string;
}

export function showToast({ type, title, message }: ShowToastParams): void {
  const hapticMap = {
    success: notificationSuccess,
    error: notificationError,
    info: notificationWarning,
  };

  hapticMap[type]();

  toast[type](title, { description: message });
}
```

### logger.ts

No external API dependency — use as-is.

```typescript
type LogLevel = "debug" | "info" | "warn" | "error";

const LOG_LEVELS: Record<LogLevel, number> = {
  debug: 0,
  info: 1,
  warn: 2,
  error: 3,
};

const CURRENT_LEVEL: LogLevel = __DEV__ ? "debug" : "warn";

function shouldLog(level: LogLevel): boolean {
  return LOG_LEVELS[level] >= LOG_LEVELS[CURRENT_LEVEL];
}

export function debug(message: string, data?: unknown): void {
  if (shouldLog("debug")) console.debug(`[DEBUG] ${message}`, data ?? "");
}

export function info(message: string, data?: unknown): void {
  if (shouldLog("info")) console.info(`[INFO] ${message}`, data ?? "");
}

export function warn(message: string, data?: unknown): void {
  if (shouldLog("warn")) console.warn(`[WARN] ${message}`, data ?? "");
}

export function error(message: string, data?: unknown): void {
  if (shouldLog("error")) console.error(`[ERROR] ${message}`, data ?? "");
}
```

### env.ts

**Library**: `expo-constants`
**Purpose**: Typed access to env vars from Expo config extra
**Spec**:

- Read vars from `Constants.expoConfig?.extra`
- Typed `Env` interface — only include keys for enabled services
- Adapt fields based on enabled services (Supabase, Sentry, RevenueCat)

> Fetch `expo-constants` docs via Context7 before generating.

**Fallback** (verify API):

```typescript
import Constants from "expo-constants";

interface Env {
  // If Supabase:
  SUPABASE_URL: string;
  SUPABASE_ANON_KEY: string;
  // If Sentry:
  SENTRY_DSN: string;
  // If RevenueCat:
  REVENUECAT_API_KEY: string;
}

function getEnv(): Env {
  const extra = Constants.expoConfig?.extra ?? {};

  return {
    SUPABASE_URL: extra.supabaseUrl ?? "",
    SUPABASE_ANON_KEY: extra.supabaseAnonKey ?? "",
    SENTRY_DSN: extra.sentryDsn ?? "",
    REVENUECAT_API_KEY: extra.revenueCatApiKey ?? "",
  };
}

export const env = getEnv();
```

### error-mapper.ts

**Library**: `i18next` (TFunction type only)
**Purpose**: Map backend error codes to i18n keys
**Spec**:

- `ERROR_MAP` record: error code string -> i18n key
- `mapError(error, t)` returns translated user-facing string
- Default fallback key for unknown errors

> Fetch `i18next` docs via Context7 before generating (for TFunction type).

**Fallback** (verify API):

```typescript
import { TFunction } from "i18next";

const ERROR_MAP: Record<string, string> = {
  "auth/invalid-credentials": "errors.invalidCredentials",
  "auth/email-in-use": "errors.emailInUse",
  "auth/weak-password": "errors.weakPassword",
  "auth/user-not-found": "errors.userNotFound",
  "auth/too-many-requests": "errors.tooManyRequests",
  "network/offline": "errors.offline",
  "network/timeout": "errors.timeout",
  "storage/quota-exceeded": "errors.storageQuota",
  default: "errors.generic",
};

export function mapError(error: unknown, t: TFunction): string {
  if (error instanceof Error) {
    const key = ERROR_MAP[error.message] ?? ERROR_MAP.default;
    return t(key);
  }
  return t(ERROR_MAP.default);
}
```

### config.ts

No external API dependency — use as-is. Replace `{{placeholders}}` with actual values.

```typescript
export const APP_CONFIG = {
  APP_NAME: "{{APP_NAME}}",
  SUPPORT_EMAIL: "{{SUPPORT_EMAIL}}",
  PRIVACY_URL: "{{PRIVACY_URL}}",
  TERMS_URL: "{{TERMS_URL}}",
  APP_STORE_URL: "{{APP_STORE_URL}}",
  PLAY_STORE_URL: "{{PLAY_STORE_URL}}",
} as const;
```

## If Notifications

### notifications.ts

**Library**: `expo-notifications`
**Purpose**: Notification handler setup + schedule/cancel helpers
**Spec**:

- `setNotificationHandler` with all required fields (check current SDK — SDK 54+ requires `shouldShowBanner` and `shouldShowList`)
- `scheduleNotification(seconds, title, body)` — cancels previous, schedules new with TIME_INTERVAL trigger
- `cancelNotification()` — cancels by identifier
- Use app-specific notification ID constant

> Fetch `expo-notifications` docs via Context7 before generating. Pay attention to required handler fields — these change between SDK versions.

**Fallback** (verify API — handler fields may have changed):

```typescript
import * as Notifications from "expo-notifications";

Notifications.setNotificationHandler({
  handleNotification: async () => ({
    shouldShowAlert: true,
    shouldPlaySound: true,
    shouldSetBadge: false,
    shouldShowBanner: true,
    shouldShowList: true,
  }),
});

const NOTIFICATION_ID = "{{APP_SLUG}}-notification";

export async function scheduleNotification(
  seconds: number,
  title: string,
  body: string,
): Promise<void> {
  await Notifications.cancelScheduledNotificationAsync(NOTIFICATION_ID);
  await Notifications.scheduleNotificationAsync({
    identifier: NOTIFICATION_ID,
    content: { title, body, sound: "default" },
    trigger: {
      type: Notifications.SchedulableTriggerInputTypes.TIME_INTERVAL,
      seconds,
      repeats: false,
    },
  });
}

export async function cancelNotification(): Promise<void> {
  await Notifications.cancelScheduledNotificationAsync(NOTIFICATION_ID);
}
```

## If Supabase

### supabase.ts

**Library**: `@supabase/supabase-js`, `expo-secure-store`
**Purpose**: Supabase client with SecureStore auth adapter
**Spec**:

- Create typed client with `Database` generic
- Auth adapter using SecureStore (`getItem`, `setItem`, `removeItem`)
- Auth options: autoRefreshToken, persistSession, detectSessionInUrl: false

> Fetch `@supabase/supabase-js` and `expo-secure-store` docs via Context7 before generating.

**Fallback** (verify API):

```typescript
import { createClient } from "@supabase/supabase-js";
import * as SecureStore from "expo-secure-store";
import { env } from "@/lib/env";
import { Database } from "@/types/database";

const ExpoSecureStoreAdapter = {
  getItem: (key: string): Promise<string | null> => {
    return SecureStore.getItemAsync(key);
  },
  setItem: (key: string, value: string): Promise<void> => {
    return SecureStore.setItemAsync(key, value);
  },
  removeItem: (key: string): Promise<void> => {
    return SecureStore.deleteItemAsync(key);
  },
};

export const supabase = createClient<Database>(
  env.SUPABASE_URL,
  env.SUPABASE_ANON_KEY,
  {
    auth: {
      storage: ExpoSecureStoreAdapter,
      autoRefreshToken: true,
      persistSession: true,
      detectSessionInUrl: false,
    },
  },
);
```

### query-client.ts

**Library**: `@tanstack/react-query`
**Purpose**: Shared QueryClient instance
**Spec**:

- staleTime: 5 min, retry: 2, refetchOnWindowFocus: false
- Mutations: retry 1

> Fetch `@tanstack/react-query` docs via Context7 before generating.

**Fallback** (verify API):

```typescript
import { QueryClient } from "@tanstack/react-query";

export const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 1000 * 60 * 5,
      retry: 2,
      refetchOnWindowFocus: false,
    },
    mutations: {
      retry: 1,
    },
  },
});
```

## If Sentry

### sentry.ts

**Library**: `@sentry/react-native`
**Purpose**: Sentry init + captureException helper + re-export for root layout wrapping
**Spec**:

- `initSentry()` — guard on missing DSN, debug in dev, disabled in dev, tracesSampleRate 0.2 prod / 1.0 dev
- `captureException(error, context?)` — optional extras via `withScope`
- Re-export `Sentry` for `Sentry.wrap(RootLayout)` in root layout

> Fetch `@sentry/react-native` docs via Context7 before generating. Init API and wrapping pattern may have changed.

**Fallback** (verify API):

```typescript
import * as Sentry from "@sentry/react-native";
import { env } from "@/lib/env";

export function initSentry(): void {
  if (!env.SENTRY_DSN) return;

  Sentry.init({
    dsn: env.SENTRY_DSN,
    debug: __DEV__,
    tracesSampleRate: __DEV__ ? 1.0 : 0.2,
    enabled: !__DEV__,
  });
}

export function captureException(
  error: unknown,
  context?: Record<string, unknown>,
): void {
  if (context) {
    Sentry.withScope((scope) => {
      Object.entries(context).forEach(([key, value]) => {
        scope.setExtra(key, value);
      });
      Sentry.captureException(error);
    });
  } else {
    Sentry.captureException(error);
  }
}

export { Sentry };
```

## If i18n

### i18n.ts

**Library**: `i18next`, `react-i18next`, `expo-localization`
**Purpose**: i18n setup with device language detection
**Spec**:

- Init i18next with react-i18next plugin
- Detect device language via expo-localization
- Fallback to 'en'
- Load JSON resources from `@/locales/`

> Fetch `i18next`, `react-i18next`, and `expo-localization` docs via Context7 before generating.

**Fallback** (verify API):

```typescript
import i18n from "i18next";
import { initReactI18next } from "react-i18next";
import { getLocales } from "expo-localization";
import en from "@/locales/en.json";
import fr from "@/locales/fr.json";

const deviceLanguage = getLocales()[0]?.languageCode ?? "en";

i18n.use(initReactI18next).init({
  resources: {
    en: { translation: en },
    fr: { translation: fr },
  },
  lng: deviceLanguage,
  fallbackLng: "en",
  interpolation: {
    escapeValue: false,
  },
});

export default i18n;
```

## If RevenueCat

### revenue-cat.ts

**Library**: `react-native-purchases`
**Purpose**: RevenueCat init + offerings + purchase + restore
**Spec**:

- `initRevenueCat()` — guard on missing API key, debug logging in dev
- `getOfferings()` -> current offering or null
- `checkProStatus()` -> boolean (check 'pro' entitlement)
- `purchasePro(offering)` -> boolean
- `restorePurchases()` -> boolean

> Fetch `react-native-purchases` docs via Context7 before generating. Configure/init API changes frequently.

**Fallback** (verify API):

```typescript
import Purchases, { PurchasesOffering } from "react-native-purchases";
import { env } from "@/lib/env";
import * as logger from "@/lib/logger";

export async function initRevenueCat(): Promise<void> {
  if (!env.REVENUECAT_API_KEY) return;

  Purchases.configure({
    apiKey: env.REVENUECAT_API_KEY,
  });

  if (__DEV__) {
    Purchases.setLogLevel(Purchases.LOG_LEVEL.DEBUG);
  }
}

export async function getOfferings(): Promise<PurchasesOffering | null> {
  try {
    const offerings = await Purchases.getOfferings();
    return offerings.current;
  } catch (e) {
    logger.error("Failed to get offerings", e);
    return null;
  }
}

export async function checkProStatus(): Promise<boolean> {
  try {
    const customerInfo = await Purchases.getCustomerInfo();
    return customerInfo.entitlements.active["pro"] !== undefined;
  } catch (e) {
    logger.error("Failed to check pro status", e);
    return false;
  }
}

export async function purchasePro(
  offering: PurchasesOffering,
): Promise<boolean> {
  try {
    const pkg = offering.availablePackages[0];
    if (!pkg) return false;
    const { customerInfo } = await Purchases.purchasePackage(pkg);
    return customerInfo.entitlements.active["pro"] !== undefined;
  } catch (e) {
    logger.error("Purchase failed", e);
    return false;
  }
}

export async function restorePurchases(): Promise<boolean> {
  try {
    const customerInfo = await Purchases.restorePurchases();
    return customerInfo.entitlements.active["pro"] !== undefined;
  } catch (e) {
    logger.error("Restore failed", e);
    return false;
  }
}
```

### pro-gate.ts

**Library**: `expo-router` (for navigation)
**Purpose**: Hook that gates actions behind pro status
**Spec**:

- `useProGate()` returns a function `(action) => void`
- If pro: execute action. If not: redirect to paywall

> Fetch `expo-router` docs via Context7 before generating.

**Fallback** (verify API):

```typescript
import { useRouter } from "expo-router";
import { useCallback } from "react";
import { useProStore } from "@/stores/pro-store";

export function useProGate(): (action: () => void) => void {
  const isPro = useProStore((s) => s.isPro);
  const router = useRouter();

  return useCallback(
    (action: () => void) => {
      if (isPro) {
        action();
      } else {
        router.push("/(modals)/paywall");
      }
    },
    [isPro, router],
  );
}
```

### version.ts

**Library**: `expo-constants`
**Purpose**: Remote version check for force update
**Spec**:

- `getCurrentVersion()` from Expo config
- `checkForUpdate()` fetches remote JSON, returns `{ forceUpdate, latestVersion }` or null

> Fetch `expo-constants` docs via Context7 before generating.

**Fallback** (verify API):

```typescript
import Constants from "expo-constants";
import * as logger from "@/lib/logger";

interface VersionCheck {
  forceUpdate: boolean;
  latestVersion: string;
}

const VERSION_CHECK_URL = "{{VERSION_CHECK_URL}}";

export function getCurrentVersion(): string {
  return Constants.expoConfig?.version ?? "1.0.0";
}

export async function checkForUpdate(): Promise<VersionCheck | null> {
  try {
    const response = await fetch(VERSION_CHECK_URL);
    const data = await response.json();
    return {
      forceUpdate: data.forceUpdate ?? false,
      latestVersion: data.latestVersion ?? getCurrentVersion(),
    };
  } catch (e) {
    logger.error("Version check failed", e);
    return null;
  }
}
```

## Hooks

### src/hooks/use-ota-update.ts (if expo-updates)

**Library**: `expo-updates`
**Purpose**: Check for OTA updates + apply
**Spec**:

- `useOtaUpdate()` returns `{ isUpdateAvailable, isUpdating, applyUpdate }`
- Skip check in dev
- `applyUpdate()` fetches + reloads

> Fetch `expo-updates` docs via Context7 before generating.

**Fallback** (verify API):

```typescript
import { useEffect, useState } from "react";
import * as Updates from "expo-updates";
import * as logger from "@/lib/logger";

interface OtaUpdateState {
  isUpdateAvailable: boolean;
  isUpdating: boolean;
  applyUpdate: () => Promise<void>;
}

export function useOtaUpdate(): OtaUpdateState {
  const [isUpdateAvailable, setIsUpdateAvailable] = useState(false);
  const [isUpdating, setIsUpdating] = useState(false);

  useEffect(() => {
    async function check(): Promise<void> {
      if (__DEV__) return;
      try {
        const update = await Updates.checkForUpdateAsync();
        setIsUpdateAvailable(update.isAvailable);
      } catch (e) {
        logger.error("OTA check failed", e);
      }
    }
    check();
  }, []);

  async function applyUpdate(): Promise<void> {
    setIsUpdating(true);
    try {
      await Updates.fetchUpdateAsync();
      await Updates.reloadAsync();
    } catch (e) {
      logger.error("OTA update failed", e);
      setIsUpdating(false);
    }
  }

  return { isUpdateAvailable, isUpdating, applyUpdate };
}
```

### src/hooks/use-force-update.ts (if force update)

No external API dependency beyond `@/lib/version` — use as-is.

```typescript
import { useEffect, useState } from "react";
import { checkForUpdate, getCurrentVersion } from "@/lib/version";

interface ForceUpdateState {
  mustUpdate: boolean;
  latestVersion: string | null;
}

export function useForceUpdate(): ForceUpdateState {
  const [mustUpdate, setMustUpdate] = useState(false);
  const [latestVersion, setLatestVersion] = useState<string | null>(null);

  useEffect(() => {
    async function check(): Promise<void> {
      const result = await checkForUpdate();
      if (result) {
        setLatestVersion(result.latestVersion);
        setMustUpdate(
          result.forceUpdate && result.latestVersion !== getCurrentVersion(),
        );
      }
    }
    check();
  }, []);

  return { mustUpdate, latestVersion };
}
```
