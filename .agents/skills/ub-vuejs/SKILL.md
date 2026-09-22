---
name: ub-vuejs
description: Write and review Vue components and composables, especially reactivity, watchers, component contracts, and hydration. Use ub-nuxt for Nuxt runtime, routing, or server-specific behavior when available.
---

# UB Vue

Use the installed Vue version and the project's component conventions.
Composition API with `<script setup>` and TypeScript is a useful default for
new applications. Options API remains supported; preserve an existing supported
style unless migration is part of the task.

## Reactivity and component contracts

- Make props, events, models, and slot contracts clear. Do not mutate props;
  keep ownership of state explicit across components.
- Prefer derived state to watchers that merely copy one reactive value into
  another. Use watchers for side effects and define their cleanup behavior.
- Destructured reactive props are not standalone refs. Pass a getter when
  watching or forwarding them; check the installed compiler's destructuring
  behavior before relying on it.
- For composables accepting values, refs, or getters, normalize inputs inside
  the reactive effect that must track them. Use `MaybeRefOrGetter` and
  `toValue` where supported and useful.
- Register `onWatcherCleanup` synchronously before an `await`. The callback
  `onCleanup` argument has different constraints; use the API supported by the
  project. Cancel stale requests and prevent late results overwriting new state.
- Watch the smallest meaningful source. Deep watching and shallow reactivity
  both have tradeoffs; do not assume nested mutation is tracked by a shallow ref.
- Use `defineModel` and `useTemplateRef` when available and appropriate.
  A model default can desynchronize parent and child when the parent provides
  no value; make the intended initial state explicit.

## Rendering and lifetime

- Keep server and client initial output deterministic. Use SSR-safe IDs;
  do not hide avoidable hydration bugs with mismatch suppression.
- Access browser-only APIs at a client-safe point. Dispose listeners, timers,
  and subscriptions with the owning component/effect lifetime.
- Keep request-specific state out of module-level singletons in SSR.
- Prefer existing Vue/platform capabilities or an already-adopted utility
  library before adding dependencies. Measure before introducing performance
  machinery such as lazy hydration or large-list virtualization.

Test observable rendering and interaction, including meaningful async/error
states. Component tests can exercise real composables without mocking away the
reactivity under review. Use the project's Vue-aware typecheck command.

Check version-sensitive behavior in the official
[watcher guide](https://vuejs.org/guide/essentials/watchers.html),
[component model guide](https://vuejs.org/guide/components/v-model.html), and
[SSR guide](https://vuejs.org/guide/scaling-up/ssr.html).
