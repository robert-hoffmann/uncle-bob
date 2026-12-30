# ub-tailwind: Tailwind integration and migration

Use this skill for Tailwind setup, build failures, directives, source detection,
theme tokens, and requested migrations. It works against the installed version;
existing supported syntax does not itself justify an upgrade.

Use one appropriate build integration. Component-local styles may need
`@reference` for shared theme or utility context. Dynamic fragments do not form
reliably discoverable class names; use complete class strings and explicit source
registration when needed. JavaScript plugins remain valid through `@plugin`.

“Use `ub-tailwind` to fix missing classes in this component library.”
“Set up Tailwind in this Nuxt project using the supported build integration.”

Setup loads the framework recipes; explicit upgrades load migration traps.
Nuxt Vite integration belongs in Nuxt configuration. Preserve focus, contrast,
and state behavior when changing utilities, and inspect the resulting UI after
the build. CSS cascade and layout reasoning remain with `ub-css` when needed.

Source: `.agents/skills/ub-tailwind/SKILL.md`.
Conditional detail: `.agents/skills/ub-tailwind/references/framework-recipes.md`.
