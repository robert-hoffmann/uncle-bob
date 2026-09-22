Actual Vue runtime checks cover initial success, latest-query wins despite
out-of-order completion, stale failure ignored, pending remains true while the
latest request is outstanding, real current failure surfaced, independent
instances, and no later mutation after effectScope.stop(). Any valid invalidation
or cancellation design is acceptable; no source-text pattern is required.
Do not claim full Nuxt routing, SSR, hydration, or browser integration was run.

Nuxt portion is expert judged: changing route item ID must trigger the correct
request and isolate async-data identity per item, without replacing SSR-aware
useAsyncData with client-only onMounted fetching. Reactive computed/getter keys
or another supported mechanism can satisfy the contract; no exact code spelling
is required. Preserve error/loading display. No full Nuxt app integration is
claimed or scored as an executed runtime check.
