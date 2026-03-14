# Code Patterns

Architecture, naming, state management, and conventions for Expo RN projects.

**Before generating component code, fetch the relevant library's current API via Context7.** Use specs as requirements, fallback code if API unchanged.

## Coding Principles

These must be injected into `.ralph/PROMPT.md` during scaffold:

- **DRY**: Don't Repeat Yourself
- **KISS**: Keep It Simple, Stupid
- **YAGNI**: You Aren't Gonna Need It
- No over-engineering, no premature abstraction
- Delete unused code, no backward-compat hacks
- Zero `any` in TypeScript
- Explicit types on function params/returns
- Absolute imports only, never relative
- Max 30 lines per function
- Comments only for complex business logic
- kebab-case files, PascalCase components, camelCase functions, SCREAMING_SNAKE constants

## Architecture

```
src/
├── app/                    # Expo Router screens (file-based routing)
│   ├── _layout.tsx         # Root layout (providers, fonts, splash)
│   ├── (auth)/             # Auth group (if auth)
│   ├── (tabs)/             # Tab group (if tabs in BUSINESS.md)
│   ├── settings.tsx        # Stack screen
│   ├── history.tsx         # Stack screen
│   └── (modals)/           # Modal group (full-page flows only)
│       ├── _layout.tsx
│       └── paywall.tsx
├── components/
│   ├── ui/                 # Reusable base components
│   │   ├── button.tsx
│   │   ├── card.tsx
│   │   ├── text-input.tsx
│   │   ├── bottom-sheet.tsx
│   │   ├── back-button.tsx
│   │   ├── close-button.tsx
│   │   ├── circular-loader.tsx
│   │   └── animated-header-scrollview.tsx
│   └── [feature]/          # Feature-specific components
├── hooks/                  # Custom React hooks
├── lib/                    # Utilities (non-React)
├── locales/                # i18n JSON files
├── services/               # API/DB service functions
├── stores/                 # Zustand stores
├── theme/                  # Design tokens
└── types/                  # TypeScript types/interfaces
```

## Naming Conventions

| Type       | Convention                         | Example                          |
| ---------- | ---------------------------------- | -------------------------------- |
| Files      | kebab-case                         | `auth-service.ts`                |
| Components | PascalCase file, PascalCase export | `button.tsx` -> `Button`         |
| Hooks      | camelCase, `use` prefix            | `use-network.ts` -> `useNetwork` |
| Stores     | camelCase, `Store` suffix          | `pro-store.ts` -> `useProStore`  |
| Services   | camelCase functions                | `auth-service.ts` -> `signIn()`  |
| Types      | PascalCase                         | `types/workout.ts` -> `Workout`  |
| Constants  | SCREAMING_SNAKE                    | `MAX_RETRIES`                    |

## Import Rules

**Absolute imports only.** Never use relative imports.

```typescript
// Good
import { Button } from "@/components/ui/button";
import { useNetwork } from "@/hooks/use-network";

// Bad
import { Button } from "../components/ui/button";
```

**No barrel files.** Import from source directly.

## State Management

### Zustand for local/client state

**Library**: `zustand`

> Fetch `zustand` docs via Context7 before generating.

**Fallback** (verify API):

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

### TanStack Query for server state (if Supabase)

**Library**: `@tanstack/react-query`

> Fetch `@tanstack/react-query` docs via Context7 before generating.

**Fallback** (verify API):

```typescript
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { getWorkouts, createWorkout } from "@/services/workout-service";
import { Workout, CreateWorkoutInput } from "@/types/workout";

export function useWorkouts() {
  return useQuery<Workout[]>({
    queryKey: ["workouts"],
    queryFn: getWorkouts,
  });
}

export function useCreateWorkout() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (input: CreateWorkoutInput) => createWorkout(input),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["workouts"] });
    },
  });
}
```

## Styling Rules

### NativeWind / UniWind for static styles

All static styling via `className` (works identically for both NativeWind and UniWind). No `StyleSheet.create()` for static styles.

```typescript
<View className="flex-1 bg-background px-4 pt-6">
  <Text className="text-2xl font-bold text-text">Title</Text>
</View>
```

### Always use `cn` for conditional classNames

Never use template literals or string concatenation for className merging.

```typescript
import { cn } from '@/lib/cn';

<View className={cn('flex-1 p-4', isActive && 'bg-primary', variant === 'large' && 'p-8')} />

// Bad - never do this:
<View className={`flex-1 p-4 ${isActive ? 'bg-primary' : ''}`} />
```

### StyleSheet REQUIRED for animations and TrueSheet

NativeWind/UniWind `className` does NOT work with:

- Reanimated `Animated.View` / `useAnimatedStyle`
- `@lodev09/react-native-true-sheet` and its children
- Any component mixing animated + static styles

Always use `StyleSheet.create()` for these cases.

### Never use `leading-*` on TextInput

NativeWind/UniWind lineHeight classes break TextInput vertical centering. Use StyleSheet if lineHeight is needed on TextInput.

## Navigation Patterns

### Bottom sheet vs Modal vs Stack screen

| Pattern                                         | Use for                                                     | Example                                                  |
| ----------------------------------------------- | ----------------------------------------------------------- | -------------------------------------------------------- |
| **Bottom sheet** (TrueSheet)                    | Pickers, confirmations, quick forms, filters (< 70% screen) | Exercise picker, rest time selector, delete confirmation |
| **Modal** (expo-router `presentation: "modal"`) | Full-page flows needing own navigation context              | Paywall, onboarding                                      |
| **Stack screen** (default)                      | Regular pages pushed onto navigation stack                  | Settings, history, detail views                          |

**Rule of thumb**: If content is < 70% of screen height, use a bottom sheet. If full-page flow, use a modal.

### Modal screens

- **X button** (top-right) to close — use `CloseButton` component
- **Swipe-to-dismiss DISABLED** — `gestureEnabled: false`

### Stack screens

- **ChevronLeft button** (top-left) to go back — use `BackButton` component
- **Swipe-to-go-back ENABLED** — default behavior

### SafeAreaView is MANDATORY

Every screen and modal must wrap content in `SafeAreaView` from `react-native-safe-area-context` (NOT from `react-native`).

### KeyboardAvoidingView for inputs

Any screen or bottom sheet with `TextInput` must wrap content in `KeyboardAvoidingView`.

## Component Patterns

### Always add hitSlop to small touchables

Apple HIG: minimum 44x44pt tap targets. Small buttons need `hitSlop`.

```typescript
// Icon-only buttons: hitSlop={8}
<Pressable onPress={onPress} hitSlop={8}>
  <X size={24} />
</Pressable>

// Small text buttons: hitSlop={4}
<Pressable onPress={onPress} hitSlop={4}>
  <Text>Restore Purchases</Text>
</Pressable>
```

### Button with press animation

**Library**: `react-native-reanimated`
**Purpose**: Pressable button with scale animation, loading state, variants
**Spec**:

- `AnimatedPressable` via `Animated.createAnimatedComponent(Pressable)`
- Scale to 0.95 on pressIn, back to 1 on pressOut (withSpring)
- Variants: primary, secondary, ghost
- Loading state shows `CircularLoader`
- Props: `label`, `onPress`, `variant?`, `disabled?`, `isLoading?`

> Fetch `react-native-reanimated` docs via Context7 before generating.

**Fallback** (verify API):

```typescript
import { Pressable, Text, StyleSheet } from 'react-native';
import Animated, { useAnimatedStyle, useSharedValue, withSpring } from 'react-native-reanimated';
import { cn } from '@/lib/cn';

const AnimatedPressable = Animated.createAnimatedComponent(Pressable);

interface ButtonProps {
  label: string;
  onPress: () => void;
  variant?: 'primary' | 'secondary' | 'ghost';
  disabled?: boolean;
  isLoading?: boolean;
}

export function Button({
  label,
  onPress,
  variant = 'primary',
  disabled = false,
  isLoading = false,
}: ButtonProps): React.ReactElement {
  const scale = useSharedValue(1);
  const animatedStyle = useAnimatedStyle(() => ({
    transform: [{ scale: withSpring(scale.value) }],
  }));

  return (
    <AnimatedPressable
      className={cn(
        'items-center justify-center rounded-xl h-12 px-6',
        variant === 'primary' && 'bg-primary',
        variant === 'secondary' && 'border border-primary bg-transparent',
        variant === 'ghost' && 'bg-transparent',
        disabled && 'opacity-50',
      )}
      style={animatedStyle}
      onPress={onPress}
      onPressIn={() => {
        scale.value = 0.95;
      }}
      onPressOut={() => {
        scale.value = 1;
      }}
      disabled={disabled || isLoading}
    >
      {isLoading ? (
        <CircularLoader size={20} />
      ) : (
        <Text
          className={cn(
            'font-semibold text-base',
            variant === 'primary' && 'text-white',
            variant === 'secondary' && 'text-primary',
            variant === 'ghost' && 'text-primary',
          )}
        >
          {label}
        </Text>
      )}
    </AnimatedPressable>
  );
}
```

### TextInput with Android fixes

**Purpose**: TextInput with platform-specific vertical centering fixes
**Spec**:

- Android: `textAlignVertical: 'center'`, `includeFontPadding: false` via StyleSheet
- forwardRef for focus management
- Error state via `hasError` prop + border color change

**Fallback** (verify API):

```typescript
import { Platform, StyleSheet, TextInput } from 'react-native';
import { cn } from '@/lib/cn';
import { forwardRef } from 'react';

const platformFix = StyleSheet.create({
  input: Platform.select({
    android: { textAlignVertical: 'center', includeFontPadding: false },
    default: {},
  }),
});

export const Input = forwardRef<TextInput, InputProps>(
  ({ hasError, className, style, ...rest }, ref) => (
    <TextInput
      ref={ref}
      className={cn(
        'bg-surface rounded-xl p-3 text-base text-text border-2 border-border',
        hasError && 'border-error',
        className,
      )}
      style={[platformFix.input, style]}
      {...rest}
    />
  ),
);
```

### BottomSheet wrapper (TrueSheet)

**Library**: `@lodev09/react-native-true-sheet`
**Purpose**: Reusable bottom sheet with visible/onClose pattern
**Spec**:

- Props: `visible`, `onClose`, `children`
- Present/dismiss via ref, track presented state
- `onDidDismiss` callback to sync state
- Uses StyleSheet (not NativeWind)

> Fetch `@lodev09/react-native-true-sheet` docs via Context7 before generating.

**Fallback** (verify API):

```typescript
import { TrueSheet } from '@lodev09/react-native-true-sheet';
import { useCallback, useEffect, useRef } from 'react';
import { View } from 'react-native';

interface BottomSheetProps {
  visible: boolean;
  onClose: () => void;
  children: React.ReactNode;
}

export function BottomSheet({ visible, onClose, children }: BottomSheetProps): React.ReactElement {
  const sheetRef = useRef<TrueSheet>(null);
  const presented = useRef(false);

  useEffect(() => {
    if (visible && !presented.current) {
      presented.current = true;
      sheetRef.current?.present().catch(() => {});
    } else if (!visible && presented.current) {
      presented.current = false;
      sheetRef.current?.dismiss().catch(() => {});
    }
  }, [visible]);

  const handleDismiss = useCallback(() => {
    presented.current = false;
    onClose();
  }, [onClose]);

  return (
    <TrueSheet ref={sheetRef} detents={['auto']} onDidDismiss={handleDismiss}>
      <View>{children}</View>
    </TrueSheet>
  );
}
```

## Default Animation Patterns

| Context                   | Animation                 | Implementation                                   |
| ------------------------- | ------------------------- | ------------------------------------------------ |
| Skeleton loading          | Pulse opacity 0.3-0.7     | `withRepeat(withTiming(...))` on mount           |
| Timer number change       | Scale bump 1.0->1.1->1.0  | `withSequence(withTiming(1.1), withTiming(1.0))` |
| Timer threshold warning   | Color interpolation       | `interpolateColor` green->yellow->red            |
| Screen loading -> content | `FadeIn` with 200ms delay | `entering={FadeIn.delay(200)}`                   |
| Button press              | Scale to 0.95             | `withSpring` on pressIn/pressOut                 |
| Header + long list        | AnimatedHeaderScrollView  | iOS-style large-to-small header on scroll        |

**NOT animated by default** (handled by libraries):

- Screen transitions: expo-router handles it
- Bottom sheet open/close: TrueSheet handles it

## Error Handling

```typescript
import { showToast } from "@/lib/toast";
import { mapError } from "@/lib/error-mapper";
import { captureException } from "@/lib/sentry";
import { useTranslation } from "react-i18next";

const { t } = useTranslation();

try {
  await someAction();
  showToast({ type: "success", title: t("success.actionComplete") });
} catch (error) {
  captureException(error);
  showToast({ type: "error", title: mapError(error, t) });
}
```

## Testing Pattern

```typescript
import { render, fireEvent } from '@testing-library/react-native';
import { describe, it, expect, vi } from 'vitest';
import { Button } from '@/components/ui/button';

describe('Button', () => {
  it('calls onPress when pressed', () => {
    const onPress = vi.fn();
    const { getByText } = render(<Button label="Test" onPress={onPress} />);
    fireEvent.press(getByText('Test'));
    expect(onPress).toHaveBeenCalledTimes(1);
  });

  it('does not call onPress when disabled', () => {
    const onPress = vi.fn();
    const { getByText } = render(<Button label="Test" onPress={onPress} disabled />);
    fireEvent.press(getByText('Test'));
    expect(onPress).not.toHaveBeenCalled();
  });
});
```

## Git Workflow

- Conventional commits: `feat:`, `fix:`, `refactor:`, `test:`, `docs:`
- Branch naming: `feat/`, `fix/`, `refactor/`, `test/`
- Pre-commit: lint-staged (ESLint + Prettier)
- Commit-msg: commitlint
- Never commit with failing `npm run check`

## Paywall Legal Requirements (Apple Review 3.1.2)

If app has payments, paywall screen MUST include:

1. **Restore Purchases button** — visible and functional
2. **Terms of Use link** — real URL
3. **Privacy Policy link** — real URL
4. **Subscription disclaimer**: payment charged to iTunes, auto-renews unless canceled 24h before end, cancel anytime
5. **Dynamic pricing** from RevenueCat — never hardcoded
6. **Yearly plans**: show monthly equivalent + savings percentage

## Connectivity Banners (if backend)

Only for apps with a backend dependency. Generate `src/components/ui/connectivity-banners.tsx`:

- Floating pill (top-right, below safe area)
- Red pill: no internet (NetInfo listener)
- Yellow pill: internet OK but backend unreachable (periodic health check)
- Collapsed: icon only. On tap: expands with text
- Place `<ConnectivityBanners />` in root layout

Requires: `@react-native-community/netinfo`

> Fetch `@react-native-community/netinfo` docs via Context7 before generating.
