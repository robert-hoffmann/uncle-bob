# Tailwind setup by environment

Read only when adding or repairing integration. Check installed versions and
existing plugins first; these are CSS-first setup patterns, not instructions
to upgrade a project using an older supported integration.

## Vite and Nuxt

Install `tailwindcss` and `@tailwindcss/vite` through the project's package
manager. Register the plugin once. For a plain Vite app, use its Vite config
and import the main stylesheet from the app entry point.

For Nuxt, register the Vite plugin and stylesheet in `nuxt.config`:

```ts
import tailwindcss from "@tailwindcss/vite";

export default defineNuxtConfig({
  css: ["~/assets/css/main.css"],
  vite: {
    plugins: [tailwindcss()],
  },
});
```

Place the stylesheet under the actual app source directory's `assets/css`.
It contains `@import "tailwindcss";`. Do not also add a Nuxt Tailwind module
unless that separate integration is intentionally chosen and compatible.

For an SFC style block that uses shared utilities or theme context:

```css
@reference "../assets/css/main.css";
```

Adapt the relative path to the component. If only the default Tailwind theme
is needed, `@reference "tailwindcss";` can supply that context.

## Other build environments

Use `@tailwindcss/postcss` when integrating with PostCSS or
`@tailwindcss/cli` for a CLI build. Choose the existing pipeline where possible.
The browser CDN is useful for prototypes and development; use a build output
for production delivery.

Official sources: [Vite](https://tailwindcss.com/docs/installation/using-vite),
[Nuxt](https://tailwindcss.com/docs/installation/framework-guides/nuxt),
[PostCSS](https://tailwindcss.com/docs/installation/using-postcss), and
[browser CDN](https://tailwindcss.com/docs/installation/play-cdn).
