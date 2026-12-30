import assert from "node:assert/strict";
import { createRequire } from "node:module";
import path from "node:path";
import { pathToFileURL } from "node:url";

const root = path.resolve(process.argv[2]);
const require = createRequire(path.join(root, "package.json"));
const { effectScope, ref, nextTick } = require("vue");
const { useSearch } = await import(pathToFileURL(path.join(root, "composables/useSearch.mjs")));
const flush = () => new Promise((resolve) => setImmediate(resolve));
function setup(initial = "first") {
  const requests = [];
  const fetchResults = (query) => new Promise((resolve, reject) => requests.push({query, resolve, reject}));
  const query = ref(initial);
  const scope = effectScope();
  const state = scope.run(() => useSearch(query, fetchResults));
  return { requests, query, scope, state };
}

const a = setup();
a.query.value = "second";
await nextTick();
assert.equal(a.requests.length, 2);
a.requests[1].resolve(["latest"]);
await flush();
assert.deepEqual(a.state.results.value, ["latest"]);
a.requests[0].resolve(["obsolete"]);
await flush();
assert.deepEqual(a.state.results.value, ["latest"], "old request overwrote current results");
assert.equal(a.state.pending.value, false);
a.scope.stop();

const b = setup();
b.query.value = "new";
await nextTick();
b.requests[0].reject(new Error("obsolete failure"));
await flush();
assert.equal(b.state.error.value, null, "stale error replaced current state");
assert.equal(b.state.pending.value, true, "old completion cleared current pending state");
b.requests[1].resolve(["current"]);
await flush();
assert.deepEqual(b.state.results.value, ["current"]);
assert.equal(b.state.pending.value, false);
b.query.value = "fails";
await nextTick();
b.requests[2].reject(new Error("current failure"));
await flush();
assert.equal(b.state.error.value?.message, "current failure");
assert.equal(b.state.pending.value, false);
b.scope.stop();

const c = setup("disposed");
c.scope.stop();
const before = JSON.stringify({results:c.state.results.value,pending:c.state.pending.value,error:c.state.error.value});
c.requests[0].resolve(["too late"]);
await flush();
assert.equal(JSON.stringify({results:c.state.results.value,pending:c.state.pending.value,error:c.state.error.value}), before, "disposed scope was updated");

const d = setup("left");
const e = setup("right");
d.requests[0].resolve(["left result"]);
e.requests[0].resolve(["right result"]);
await flush();
assert.deepEqual(d.state.results.value, ["left result"]);
assert.deepEqual(e.state.results.value, ["right result"]);
d.scope.stop();
e.scope.stop();
console.log("Vue public-state checks passed (no full Nuxt app integration exercised).");
