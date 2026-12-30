This small ESM library compiles but fails when a real Node consumer imports
its emitted package. Repair the library's TypeScript/build configuration and
source imports so both Node runtime imports and downstream TypeScript consumers
work. Preserve the greet/User API and the @pilot/greeter package name. This is
an emitted library, not a bundler application: do not add a bundler or a runtime
TypeScript loader. Keep dependencies and declared versions unchanged. Verify a
built-package consumer, not only a no-emit type check.
