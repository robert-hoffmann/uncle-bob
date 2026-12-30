---
name: ub-tailwind
description: Set up, debug, migrate, and review Tailwind CSS integration, directives, utilities, and theme tokens. Plain CSS cascade and layout concerns belong to ub-css when available.
---

# UB Tailwind

Use the installed Tailwind version, build integration, and browser support
contract. Existing supported syntax is not a reason to upgrade the project.
Check official documentation for version-sensitive setup or migration behavior.

## Integration and styling

- Use one appropriate build integration. Vite, PostCSS, CLI, and browser CDN
  are different paths; do not combine them accidentally or introduce a second
  pipeline into an already configured application.
- For a requested new setup, read
  [framework-recipes.md](references/framework-recipes.md). Nuxt plugin wiring
  belongs in Nuxt configuration, not an invented standalone Vite config.
- In CSS-first projects, use theme variables for shared design tokens and
  preserve the project's source of truth. Utilities and plain CSS should agree
  on the same values.
- Component-local styles using `@apply` or `@variant` may need `@reference`
  to the main stylesheet's theme/utilities. Reference supplies context without
  duplicating its CSS; importing the whole stylesheet into every component
  does not solve the same problem.
- Keep class names statically discoverable. Map variants to complete class
  strings; dynamic string interpolation can produce classes absent from the
  build. Use explicit source registration when files lie outside detection.
- `@plugin` remains the supported way to load JavaScript plugins such as the
  official Typography plugin. `@config` supports JavaScript configuration;
  check its limits instead of treating every use as an error.
- Preserve accessible focus, contrast, and state behavior when replacing
  utilities. Similar-looking utility names may have different values after
  a major upgrade.

For an explicit upgrade, read
[tailwind-legacy-to-modern-migration.md](references/tailwind-legacy-to-modern-migration.md).
Do not apply migration replacements to unrelated edits.

Run the configured build and inspect affected UI states; successful class
generation does not prove layout or interaction correctness. Use `ub-css`
when available for substantial cascade, layout, or browser-fallback decisions.

Sources: [Tailwind documentation](https://tailwindcss.com/docs),
[directives](https://tailwindcss.com/docs/functions-and-directives), and
[source detection](https://tailwindcss.com/docs/detecting-classes-in-source-files).
