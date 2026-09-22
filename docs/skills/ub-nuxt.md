# ub-nuxt: Nuxt data and runtime boundaries

Use this skill for Nuxt configuration, data fetching, rendering, routes, modules,
and server behavior. It respects the detected version, source layout, directory
overrides, layers, and deployment target.

Secrets and privileged behavior stay server-side. Browser initialization cannot
leak into server imports. Request-specific state must remain isolated. Initial
page data uses Nuxt-aware primitives so SSR data can reach hydration without
unintended duplicate fetches; event-driven requests have different needs.

“Use `ub-nuxt` to review this route's data identity and hydration behavior.”
“Fix the server/client boundary without relocating our existing app layout.”

The async-data reference loads when changing data fetching. It explains keys,
shared option consistency, cancellation, shallow data, and cache identity.
Component reactivity, compiler contracts, or Tailwind setup can bring in their
specialists when needed. A Nuxt project does not automatically load every sibling.

Source: `.agents/skills/ub-nuxt/SKILL.md`.
Conditional detail: `.agents/skills/ub-nuxt/references/nuxt-vue-patterns.md`.
