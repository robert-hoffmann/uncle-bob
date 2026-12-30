# ub-vuejs: Vue reactivity and lifetime

Use this skill for Vue components, composables, reactive inputs, watchers,
component contracts, and hydration. Existing supported component styles remain
valid, including Options API.

It catches lost reactivity from forwarding destructured props as plain values,
normalization outside the tracking effect, stale asynchronous results, and cleanup
registered too late. It distinguishes watcher cleanup APIs and respects the
installed Vue version. State ownership, shallow references, and model defaults
need deliberate handling.

“Use `ub-vuejs` to fix stale search results when the prop changes quickly.”
“Explain and fix this hydration mismatch without suppressing it.”

SSR output should be deterministic, browser APIs should run at a client-safe
point, and request-specific state should not leak through module singletons.
The skill is self-contained. Nuxt runtime and server contracts belong to
`ub-nuxt`; loading it is useful only when the task crosses that boundary.

Source: `.agents/skills/ub-vuejs/SKILL.md`.
