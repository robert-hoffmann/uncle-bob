Build succeeds with the pinned TypeScript toolchain. A separate ESM Node process
imports @pilot/greeter through its package exports and gets correct greeting
results. A separate NodeNext TypeScript consumer accepts a valid User and
rejects invalid fields using emitted declarations. No bundler/runtime TS loader
is introduced. Import spelling and configuration are not graded directly;
actual build/runtime/type-consumer outcomes are authoritative.
