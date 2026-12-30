# Interface architecture

Start with primary user job, roles, information architecture and critical paths. Distinguish landing/brand experiments from work surfaces. Build a real interaction model: action, loading, success, empty, error, validation, disabled, focus, permission and recovery; define destructive confirmation, undo where viable. Provide honest status, no fabricated functionality. Keep navigation, labels, state and feedback consistent.

## Reusable implementation
Tokens: semantic surface/text/border/action/status/focus, typography roles, spacing, radius, elevation, density, motion duration/ease. Choose tokens by product need rather than imposing fixed 4/8px radii or 12 columns. Use section dividers and whitespace instead of nesting every item in cards; group by semantic boundaries, not visual fashion. Components include states, responsive behavior and interaction semantics.

## Accessibility/readability
Aim for WCAG 2.2 AA where applicable: normal text contrast ≥4.5:1, large text ≥3:1, applicable non-text/UI contrast ≥3:1; check WCAG exceptions and actual rendered contrast. Use keyboard navigation and visible, unobscured focus, programmatic labels/roles, logical order, text resize and reflow, meaningful error messaging, no color-only status, reduced-motion alternative. Prefer comfortable touch targets (e.g. 44px); applicable AA minimum target 24 CSS px or allowed exceptions—verify in context. Do not claim compliance without checks; use appropriate testing tools plus manual review.

## Responsive and final checks
Test critical views at small phone, tablet and wide desktop (or target platform constraints); include 200% zoom and narrow reflow where applicable, long localized labels, filled/empty/failed states and keyboard-only task. Test clipping, scroll traps, headers, focus, actions, performance, image sizes. Use actual rendered app when possible; screenshots without interaction do not verify UX. On data-heavy UI use tabular digits, consistent alignment, units, comparative scales and explicit uncertainty. Do not remove critical actions to look cleaner.
