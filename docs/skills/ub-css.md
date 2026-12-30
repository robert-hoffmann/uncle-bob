# ub-css: CSS behavior and accessibility

Use this skill for plain CSS and component styles: cascade, layout, tokens,
theming, accessibility, and browser compatibility. It starts from the existing
style system and actual browser targets.

Cascade layers can change precedence even when selectors stay the same. Keep
specificity manageable, inspect inheritance and unlayered rules, and reuse shared
tokens without converting every local value into a design-system feature.
Container queries answer component-space questions; media queries answer
viewport conditions.

“Use `ub-css` to diagnose why this override loses in the cascade.”
“Review keyboard focus, zoom, and reduced-motion behavior in this component.”

Visible focus, contrast, reflow, and relevant user preferences need checks of the
actual result. A successful stylesheet build does not establish accessibility.
This self-contained skill does not require a token pipeline, fixed layer stack,
or browser fallback machinery for every task. Tailwind-specific integration
belongs to `ub-tailwind`.

Source: `.agents/skills/ub-css/SKILL.md`.
