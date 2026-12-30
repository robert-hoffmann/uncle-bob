---
name: ub-css
description: Write and review plain CSS or component styles, including cascade, layout, tokens, theming, accessibility, and browser fallbacks. Tailwind setup and directives belong to ub-tailwind when available.
---

# UB CSS

Start from the existing styling system and supported browser targets. Reuse its
tokens, selectors, and component boundaries. A local styling fix does not need
a new token format, preprocessor, cascade architecture, or design system.

## Cascade and layout

- Keep specificity low enough for intentional overrides. Check inheritance,
  unlayered rules, and existing layer order before adding `!important` or a
  stronger selector. Introducing layers can change precedence even when
  selectors stay identical.
- Use semantic tokens for shared design decisions; keep genuinely local values
  local. If multiple tools consume tokens, preserve one source of truth.
  DTCG is useful for token interchange, not required for ordinary app styling.
- Prefer Grid/Flex and logical properties where they fit the layout and writing
  modes. Use container queries when a component depends on its available space;
  use media queries for viewport conditions.
- Keep nesting shallow and selectors resilient to incidental DOM changes.
  Prefer CSS over JavaScript for visual states that CSS can express clearly.
- In Vue styles, distinguish scoped-selector behavior from inheritance and
  explicitly global styles. Use CSS variables for theme values and `v-bind()`
  for values that actually depend on component state.

## Accessibility and compatibility

- Preserve visible keyboard focus, readable contrast, zoom/reflow, and usable
  interaction states. Color alone should not carry essential meaning.
- Respect reduced-motion and forced-color preferences when relevant; check the
  actual result rather than assuming a media query guarantees accessibility.
- Choose features against the project's browser support contract. Verify
  unfamiliar or recently changed behavior using current compatibility data.
  Use progressive enhancement and fallbacks where unsupported behavior would
  break the experience; do not add fallback machinery indiscriminately.
- Check the changed view at representative sizes and states. Layout, clipping,
  focus, and contrast defects are not proven absent by a successful CSS build.

For Tailwind directives or build integration, use `ub-tailwind` when available;
ordinary CSS reasoning remains here. Follow the project's formatter.

Useful sources: [MDN CSS](https://developer.mozilla.org/en-US/docs/Web/CSS),
[web.dev Baseline](https://web.dev/baseline), and
[Design Tokens Community Group](https://www.designtokens.org/).
