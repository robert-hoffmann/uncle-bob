# Public documentation

Explain the portable skills to people evaluating or using them. Verify behavior
against the current skill and relevant references; do not copy runtime instructions
or turn maintenance reports into product promises.

Each skill needs a matching page describing its purpose, useful behavior, invocation
examples, and boundaries. Choose the structure that suits the content. Explain
important interactions and selective loading without documenting every file equally.

Keep repository CI, evaluation records, and release controls outside this site.
Installation and migration guidance belongs here because it affects adopters.

Update navigation and local links when moving pages. Run `npm run check:docs-sync`
and `npm run docs:build` after documentation changes.
