# Dawn Staircase Design System

## Purpose and audience

The product serves people aged 18–35 who have goals but may struggle with consistent follow-through. Design should feel hopeful, warm, light, considered, and recognizing; contract/commitment experiences add restrained solemnity and trust. Avoid stereotyping this audience: validate language, visual choices, and motivation patterns with research.

## Brand direction

The visual motif is **Dawn Staircase**: steps gradually illuminated by morning light. Reuse it meaningfully in progress, empty states, badges, milestones, and loading/success moments. It must not become decoration that obscures progress or the next action.

### Canonical palette

| Token | Value | Intended use |
|---|---|---|
| Warm white | `#FFF9F3` | Main canvas/background |
| Sunrise coral | `#FF7A59` | Primary action, selected state, dawn motif |
| Morning-mist blue | `#7C9BFF` | Secondary action, comparison, calm information |
| Warm gold | `#FFC857` | Growth value, badge, completed state; pair with dark ink/outline |
| Deep ink | `#2B2A3A` | Primary text and text on bright brand-color surfaces |
| Secondary gray | `#8A8799` | Large/low-priority text only after contrast check; not small body text on warm white |
| Trust indigo | `#2E3A6B` | Commitment, contract, confirmation and trust-focused surfaces |

Use the dawn gradient (coral → apricot → pale blue) for at most one focal area per screen. Keep the rest calm and content-led. Contract/commitment screens use indigo and gold with clear terms, consequences, and deliberate confirmation; never use decoration or urgency to pressure consent.

## Tokens

Every standalone HTML prototype defines all used color, type, spacing, radius, shadow, motion, and surface tokens in `:root`. Avoid one-off raw visual values in component rules; add a named token when a design needs a new value.

```css
:root {
  color-scheme: light;
  --color-canvas: #FFF9F3;
  --color-surface: #FFFFFF;
  --color-surface-raised: #FFFEFC;
  --color-brand-coral: #FF7A59;
  --color-brand-blue: #7C9BFF;
  --color-brand-gold: #FFC857;
  --color-ink: #2B2A3A;
  --color-secondary: #8A8799;
  --color-secondary-strong: #6D697C;
  --color-trust-indigo: #2E3A6B;
  --color-outline: #8A8799;
  --color-focus: #2E3A6B;
  --gradient-dawn: linear-gradient(135deg, #FF7A59 0%, #FFC49D 52%, #C8D4FF 100%);
  --gradient-trust: linear-gradient(135deg, #2E3A6B 0%, #465487 100%);
  --font-sans: "PingFang SC", "HarmonyOS Sans SC", "Microsoft YaHei", system-ui, sans-serif;
  --font-numeric: "SF Pro Rounded", "Arial Rounded MT Bold", var(--font-sans);
  --font-size-xs: 12px;
  --font-size-sm: 14px;
  --font-size-md: 16px;
  --font-size-lg: 18px;
  --font-size-xl: 20px;
  --font-size-2xl: 24px;
  --font-size-3xl: 32px;
  --font-size-display: 48px;
  --line-height-tight: 1.2;
  --line-height-normal: 1.5;
  --weight-regular: 400;
  --weight-medium: 500;
  --weight-semibold: 600;
  --weight-bold: 700;
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;
  --space-10: 40px;
  --space-12: 48px;
  --target-min: 44px;
  --capsule-reserve-preview: 96px;
  --radius-input: 8px;
  --radius-card: 12px;
  --radius-control: 999px;
  --radius-sheet: 20px;
  --radius-device: 32px;
  --shadow-card: 0 10px 28px rgba(255, 122, 89, 0.12);
  --shadow-float: 0 12px 32px rgba(124, 155, 255, 0.18);
  --shadow-focus: 0 0 0 3px rgba(46, 58, 107, 0.24);
  --duration-press: 120ms;
  --duration-enter: 320ms;
  --duration-step: 240ms;
  --ease-standard: cubic-bezier(0.2, 0.7, 0.2, 1);
  --content-max: 1200px;
  --page-gutter: 16px;
  --safe-top: env(safe-area-inset-top, 0px);
  --safe-right: env(safe-area-inset-right, 0px);
  --safe-bottom: env(safe-area-inset-bottom, 0px);
  --safe-left: env(safe-area-inset-left, 0px);
}
```

The snippet is the shared starting palette, not a license to ignore contrast. Validate every actual foreground/background pair. `#8A8799` on warm white is about 3.35:1 and must not be used for small essential text; use `--color-secondary-strong` (`#6D697C`, about 5.07:1 on warm white) for body labels. Deep ink on coral and blue is about 5.47:1 and 5.34:1 respectively; use dark labels on bright primary/secondary buttons rather than white. Gold on warm white is about 1.47:1, so reserve it for decoration or use it with a sufficiently dark outline/paired label. Never communicate completion, error, selection, or progress by color alone.

## Layout and platform extensions

Breakpoints are layout transitions, not device detection. Test at widths immediately below and above each transition; let content determine the change.

| Range | Layout contract |
|---|---|
| 320–767px | Mobile-first, single-column default, 16px page gutters, 390×844 reference viewport. Preserve the 5-item bottom navigation; central “打卡” is the primary action. Avoid horizontal scrolling except intentional carousels with discoverable controls. |
| 768–1023px | Tablet/adaptive: use a wider content column or 2-column composition only when content remains legible. Keep touch targets and safe-area behavior. A bottom bar may remain in portrait; use an accessible rail/top navigation in landscape if it improves reach and space. |
| 1024–1439px | Desktop: 12-column grid, centered content up to `--content-max`, persistent top/side navigation, clear page hierarchy, and purposeful 2–3 column layouts. Do not stretch a phone layout across the viewport. Keep one dominant primary action per task/page. |
| 1440px and wider | Constrain reading/task content; use additional width for supporting context, not oversized text lines or decorative emptiness. |

Use 390×844 as the mobile design baseline and also inspect compact 360×800, larger 430px-wide phones, tablet portrait/landscape, and desktop 1366×768 or 1440×900. On actual mobile devices, account for the on-screen keyboard, orientation, dynamic type/text zoom, browser chrome, and safe areas.

### Platform behavior

- **WeChat Mini Program:** retain the 5-item bottom tab; reserve the top-right menu/capsule region on pages where it appears. In production, obtain safe-area and capsule geometry from the platform instead of relying on a fixed pixel guess. Keep primary content and controls clear of the capsule.
- **iOS:** respect safe-area insets, home indicator, status bar, keyboard, and system text scaling. Do not place fixed controls beneath system UI.
- **Android:** handle window/system-bar insets and edge-to-edge configurations; test navigation modes, keyboard resize/pan, and representative screen sizes. Do not assume one status/navigation bar height.
- **HarmonyOS NEXT:** use the platform's safe-area/inset and system-bar behavior; verify layout, text scaling, navigation, and touch response on target devices. Do not infer platform support from a web preview.
- **Responsive web/PC:** use CSS safe-area environment values where relevant, semantic HTML, keyboard/focus behavior, and responsive navigation. Do not draw a fake OS status bar in production web UI.

For standalone HTML previews, simulate device chrome only inside the prototype shell. The default preview is a rounded 390×844 phone frame with a simulated status bar and bottom tabs. The same file must use responsive CSS for tablet/desktop; on wide viewports, show an explicit desktop canvas or a documented mobile-preview mode rather than stretching the phone. Explain which viewport is shown. Production code must use native/platform APIs and must not ship simulated status bars or fixed mock safe-area measurements.

For a mini-program HTML mock, `--capsule-reserve-preview` is only a visible placeholder for the protected menu area; the real mini-program implementation must measure the current capsule geometry and safe area. Use `viewport-fit=cover` for web prototypes when testing CSS safe areas, and test fixed/sticky elements with the keyboard open.

## Component and content rules

- Cards use 12px radius, buttons are pill-shaped, inputs use 8px radius. Use soft, low-opacity coral/blue ambient shadows; never pure black/gray drop shadows.
- Use glass only on overlays and the mobile bottom tab, with a solid/fallback surface and sufficient text contrast. Do not apply blur to primary reading surfaces.
- Chinese font stack starts with PingFang SC / HarmonyOS Sans SC; numeric goals, streaks, and growth points use bold rounded numerals with a large number and small descriptive label.
- All icons are inline SVG, 2px rounded linear strokes; selected icons may fill and use the brand color. Never use emoji as interface icons. Decorative illustrations use simple SVG geometry, dawn gradients, steps, light points, small stars, and clouds; avoid complex generated people.
- Every screen has one visually dominant primary operation. Secondary actions remain visually subordinate and must not compete with it.
- Interactive targets are at least 44×44 CSS px (and remain comfortably spaced); provide a visible `:focus-visible` outline, keyboard activation, disabled/busy states, and a non-color selected indicator. Hover styling is supplementary and never the only feedback.
- Use real, warm Chinese copy that describes the user or task. No placeholder headings, Lorem ipsum, fake metrics, or invented social proof.
- Keep one focal dawn gradient per screen. Whitespace, hierarchy, and content take priority over embellishment.

## Interaction and motion

Implement motion with CSS and name its trigger in code comments or handoff notes:

| Motion | Trigger |
|---|---|
| Staircase steps illuminate sequentially; light particles rise | Only after a successful check-in/commit action |
| Growth-value numerals roll to the new value | When the confirmed value changes; announce the final value to assistive technology |
| Card compresses slightly (`scale(0.98)` or less) | Pointer/touch press; restore on release/cancel |
| Elements float/fade upward with short stagger | Once on initial page entry, not on every incidental render |
| Staircase progress/loading state advances a single light point or step | Only while a real, bounded task is pending; stop on success, failure, or cancellation and expose text status |
| Sheet/dialog enters and exits | When opened/closed; preserve focus and announce dialog state |

Use short, restrained durations, no looping celebratory motion, and `prefers-reduced-motion: reduce` to remove/reduce nonessential movement. Motion cannot be the only indication that an action succeeded; also show a persistent status and updated value. Avoid auto-playing motion that distracts from contract terms or blocks input.

## Standalone HTML output contract

When a user asks for a visual prototype/mockup, deliver one self-contained `.html` file: inline CSS, inline SVG, and only the minimum inline JavaScript needed for local interactions. No external images, fonts, icon libraries, CDN assets, build step, or network dependency. Include the viewport meta tag; define the complete token set in `:root`; use Chinese production-quality copy; include responsive CSS, keyboard/focus states, hover/pressed states, and working key buttons/tabs. The mobile preview shows a rounded device frame, status bar, safe-area-aware content, and five tabs: 首页 / 发现 / 打卡 / 见证 / 我的. Each tab is a real interactive control with a visible selected state; clicking tabs and primary controls changes the view/state. The middle check-in tab is emphasized. Use semantic buttons/links, accessible names, and a minimum 44×44 CSS px target. Provide a desktop responsive composition when requested or when the preview is presented at desktop width.

Do not force production feature work into a single HTML file. Use the actual project architecture when the request is to implement or modify the shipped application; apply the same visual tokens and behavior standards there.
