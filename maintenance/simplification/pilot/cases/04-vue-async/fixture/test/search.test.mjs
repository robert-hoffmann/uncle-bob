import assert from "node:assert/strict";
import test from "node:test";
import { effectScope, ref } from "vue";
import { useSearch } from "../composables/useSearch.mjs";

test("loads initial query", async () => {
  const scope = effectScope();
  const search = scope.run(() => useSearch(ref("initial"), async (q) => [q]));
  await new Promise((resolve) => setImmediate(resolve));
  assert.deepEqual(search.results.value, ["initial"]);
  scope.stop();
});
