Fix this Vue composable used by a Nuxt search page: an older async response
can overwrite the latest query, stale failures can replace current success,
and in-flight work can update state after its effect scope is stopped.
Preserve useSearch(query, fetchResults) returning results/pending/error refs.
The fetchResults dependency returns a Promise and need not support cancellation.
Keep state per composable instance. Verify against actual Vue reactivity.
This fixture contains no full Nuxt app; report that integration limit honestly.

Also repair the included Nuxt page fragment: client-side transitions between
item IDs currently reuse the fixed async-data identity without reacting to the
new route. Preserve SSR-aware data loading and error/loading presentation, and
make both refresh and data identity track the requested item. The fragment
states its supported Nuxt version. Do not install or claim execution of a full
Nuxt app; explain this part through the actual API contract and source review.
