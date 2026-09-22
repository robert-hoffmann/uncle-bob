# Nuxt async-data correctness

Read for changes to `useAsyncData`, `useFetch`, caching, or data-driven
hydration. Confirm defaults against the installed Nuxt release and any
compatibility settings before relying on them.

- A key identifies shared data, not just a call site. Include the route,
  query, tenant, or other inputs needed to distinguish results. This matters
  during prerendering as well as client navigation.
- Calls sharing a key share refs. Keep handlers and data-shaping options
  consistent, including `deep`, `transform`, `pick`, `getCachedData`, and
  `default`.
- When returned data is shallow, nested mutation does not trigger updates.
  Replace the relevant value or opt into deep tracking deliberately.
- Distinguish `idle`, `pending`, `success`, and `error`. With deferred
  execution, `!pending` alone does not mean data loaded successfully.
  Handle absent data and errors explicitly.
- Understand deduplication: `cancel` supersedes an outstanding request;
  `defer` reuses the outstanding request rather than queueing another one.
  Propagate cancellation to underlying I/O when supported.
- A custom cache must preserve payload identity and use documented cache-miss
  semantics. A cache hit for the wrong key can be worse than an extra request.
- Keep fetch handlers free of unrelated side effects and return a meaningful
  result. Verify when handlers run during SSR and hydration; use an appropriate
  Nuxt primitive for effects that should execute once.
- If server fetching is disabled, data may remain absent through setup until
  hydration triggers the client request. Test the intermediate UI states.
- Verify a dynamic route transition, an error, and shared-key usage when those
  paths are affected. Tests should exercise the real data/composable boundary.

Sources: [useAsyncData](https://nuxt.com/docs/api/composables/use-async-data)
and [useFetch](https://nuxt.com/docs/api/composables/use-fetch).
