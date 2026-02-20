# /indie-2-design

> Design system + ASCII mockups for an Expo React Native app.

## Input

Argument: path to business doc (e.g., `/indie-2-design ./docs/BUSINESS.md`)

## Output

`docs/DESIGN.md` in the current project root — includes full design system + ASCII mockups for every screen.

## Workflow

1. Read the BUSINESS.md file provided as argument
2. Ask design questions in batches
3. Produce complete design system + ASCII mockups for every screen listed in BUSINESS.md

## Question Batches

### Batch 1: Visual Direction
- **Design vibe**: Minimal/clean, glassmorphism/premium, playful/colorful, bold/sporty, luxury/dark? (propose based on domain)
- **Reference apps**: Propose 3-4 apps with visual descriptions as inspiration
- **Color mode**: Dark-first, light-first, or both? (default: dark)
- **Shape language**: Rounded vs sharp? Card-based or flat?

### Batch 2: Colors
- Propose **3 color palette options** with hex codes, based on domain + vibe
- Each palette: primary, secondary, accent, background, surface, text, semantic colors (success, warning, error, info)
- Show how each palette feels different

### Batch 3: Typography & Spacing
- **Font**: Inter (default) or suggest alternative Google Font with reasoning
- **Density**: Compact, comfortable, spacious?
- **Size scale**: Propose header/body/caption sizes

### Batch 4: Interactions
- **Animation level**: Subtle, moderate, rich?
- **Haptic feedback**: Which user actions trigger haptics?
- **Bottom sheet style**: Full-width, inset, with handle?
- **Tab bar style**: Default, custom indicator, floating?

## Output Format

Write `docs/DESIGN.md` with this exact structure:

```markdown
# Design System

## Colors

### CSS Custom Properties (global.css)
Uses CSS variables for NativeWind v4 — supports alpha modifiers natively.

```css
/* global.css */
@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  :root {
    --color-primary: 99 102 241;       /* #6366F1 */
    --color-primary-light: 129 140 248; /* #818CF8 */
    --color-primary-dark: 79 70 229;   /* #4F46E5 */
    --color-secondary: ...;
    --color-accent: ...;
    --color-background: 255 255 255;
    --color-surface: 249 250 251;
    --color-surface-elevated: 255 255 255;
    --color-text: 17 24 39;
    --color-text-secondary: 107 114 128;
    --color-text-tertiary: 156 163 175;
    --color-border: 229 231 235;
    --color-success: 34 197 94;
    --color-warning: 234 179 8;
    --color-error: 239 68 68;
    --color-info: 59 130 246;
  }

  .dark {
    --color-background: 10 10 10;
    --color-surface: 23 23 23;
    --color-surface-elevated: 38 38 38;
    --color-text: 250 250 250;
    --color-text-secondary: 163 163 163;
    --color-text-tertiary: 115 115 115;
    --color-border: 64 64 64;
  }
}
```

*Use RGB triplets (not hex) so Tailwind alpha modifiers work: `bg-primary/50`.*

### Tailwind Config
```javascript
// tailwind.config.js colors
{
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
}
```

### Token Export (src/theme/tokens.ts)
For use in non-NativeWind contexts (tab bar, status bar, etc.):
```typescript
export const colors = {
  primary: '#6366F1',
  primaryLight: '#818CF8',
  primaryDark: '#4F46E5',
  // ... all hex values for JS usage
};
```
```

## Typography

### Font Family
Font name, weights used (400, 500, 600, 700).

### Size Scale
| Name | Size | Line Height | Weight | Usage |
|------|------|-------------|--------|-------|
| h1   | 28px | 34px        | 700    | Screen titles |
| h2   | 22px | 28px        | 600    | Section headers |
| h3   | 18px | 24px        | 600    | Card titles |
| body | 16px | 22px        | 400    | Default text |
| sm   | 14px | 20px        | 400    | Secondary text |
| xs   | 12px | 16px        | 400    | Captions, labels |

## Spacing & Radius

### Spacing Scale
4, 8, 12, 16, 20, 24, 32, 40, 48, 64

### Border Radius
- sm: 8px
- md: 12px
- lg: 16px
- xl: 24px
- full: 9999px

## Component Styles

### Buttons
- Primary: bg, text, border-radius, height, pressed state
- Secondary: outline style
- Ghost: text-only
- Destructive: red variant

### Cards
- Default card style: bg, border, radius, padding, shadow
- Elevated variant
- Interactive (pressable) variant

### Inputs
- Text input: bg, border, radius, height, focus state
- Error state
- Disabled state

### Bottom Sheets
- Background, border-radius, handle style, overlay

## Animation Patterns
- Screen transitions: type, duration
- List items: stagger entrance
- Buttons: press scale
- Bottom sheets: spring config
- Toasts: slide + fade

## Haptic Patterns
| Action | Haptic Type |
|--------|-------------|
| Button press | impactLight |
| Toggle switch | impactMedium |
| Delete action | notificationWarning |
| Success | notificationSuccess |
| Error | notificationError |

## Icon Set
Map of actions to lucide icon names used throughout the app.

---

# Screen Mockups

## [Screen Name]

### Layout
```
┌─────────────────────────┐
│ Header / Status Bar     │
├─────────────────────────┤
│                         │
│   ASCII representation  │
│   of the screen         │
│   with approximate      │
│   component placement   │
│                         │
├─────────────────────────┤
│ Tab Bar                 │
└─────────────────────────┘
```

### Component Breakdown
- Header: description + NativeWind classes
- Content area: description + classes
- Each interactive element: description + classes

### Key NativeWind Classes
```
container: "flex-1 bg-background"
header: "px-4 pt-2 pb-4"
title: "text-2xl font-bold text-text"
card: "bg-surface rounded-xl p-4 mx-4 mb-3"
```

### Interactions
- Tap [element]: action
- Swipe [direction]: action
- Long press [element]: action

(Repeat for EVERY screen from BUSINESS.md)
```

## Rules
- Every single screen from BUSINESS.md must have an ASCII mockup
- ASCII mockups must show realistic content, not placeholders
- NativeWind classes must be valid and consistent across screens
- Color tokens must work for both dark and light if both are needed
- Component styles must be specific enough to implement directly
- Propose the design-ux-ui agent for review after generating
