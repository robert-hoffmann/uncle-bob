# Tailwind migration checks

Read for a requested major upgrade. Use the installed and target release's
[official upgrade guide](https://tailwindcss.com/docs/upgrade-guide); the
changes below apply when moving from the older JavaScript-first setup to
CSS-first Tailwind, not to every project edit.

- The CSS entrypoint changes from `@tailwind` directive triplets to
  `@import "tailwindcss";`.
- PostCSS and CLI integrations use their dedicated packages; Vite has a
  dedicated plugin. Remove redundant old wiring when replacing it.
- Prefixes become variant-like (`tw:flex` rather than `tw-flex`), and stacked
  variant order changes. Verify selectors, not just spelling.
- CSS-variable shorthand such as `bg-[--brand]` becomes `bg-(--brand)`.
- Automatic source detection and `@source` replace some config-based content
  and safelist behavior. Confirm generated classes for dynamic and external
  sources.
- Several shadow, blur, radius, outline, and ring utilities change names or
  defaults. Compare affected rendering rather than assuming a mechanical
  rename preserves the design.
- JavaScript config is not detected automatically in CSS-first setup;
  `@config` can load it with documented compatibility limits.
  Supported JavaScript plugins load through `@plugin`.
- Check browser requirements before upgrading. Add `@reference` where
  separately processed component styles need shared theme context.

Use the official upgrade tool when it fits the project, review its changes,
then run the build and inspect affected states and responsive layouts.
