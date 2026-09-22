---
name: ub-nuxt
description: Implement and review Nuxt runtime, data fetching, rendering, routing, configuration, modules, and server behavior. Framework-independent Vue component logic belongs to ub-vuejs when available.
---

# UB Nuxt

Inspect the installed Nuxt version, `nuxt.config`, modules, deployment target,
and source layout for the task. Honor `srcDir`, directory overrides, layers,
and generated aliases. Current defaults distinguish app source from server,
shared, and public roots; do not relocate working files during unrelated edits.

## Runtime boundaries

- Keep secrets and privileged behavior on the server. Public runtime config
  and client payloads are visible to clients.
- Keep request-specific state isolated. Avoid module-level mutable state that
  can leak across SSR requests; use Nuxt's request-aware state facilities.
- Browser APIs belong in client-safe execution. A client-only guard does not
  make a server-imported module with browser-side initialization safe.
- Put shared code where both runtimes can import it without pulling in server
  secrets or client-only dependencies.
- Choose SSR, prerendering, client rendering, or route rules according to the
  feature and deployment constraints; preserve the current mode otherwise.

## Data and integration

- Use Nuxt-aware data primitives for initial page data so server results can
  reach hydration without an unintended duplicate fetch. Plain `$fetch` fits
  event-driven requests; it is not automatically equivalent to `useFetch`.
- For async-data changes, read
  [nuxt-vue-patterns.md](references/nuxt-vue-patterns.md). Keys, shared options,
  cache identity, cancellation, and shallow data determine correctness.
- Validate server input at runtime. Keep response and error contracts clear;
  inferred TypeScript types do not validate an incoming request.
- Prefer existing Nuxt primitives before framework bypasses or new modules.
  A dependency preference is not a reason to replace working project choices.
- Preserve generated TypeScript configuration and verify the actual aliases and
  auto-imports when changing modules, layers, or source roots.

Use `ub-vuejs`, `ub-ts`, or `ub-tailwind` when available and the task actually
depends on their component, compiler, or styling contracts. Avoid loading them
solely because those technologies appear in the project.

Validate the affected route or server behavior and hydration where relevant,
using the project's Nuxt-aware tests, typecheck, and build commands.

Sources: [Nuxt documentation](https://nuxt.com/docs),
[data fetching](https://nuxt.com/docs/getting-started/data-fetching), and the
official migration guide when an upgrade is requested.
