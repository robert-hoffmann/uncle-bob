# Choose guidance by the problem

| Problem | Skill |
| --- | --- |
| Design tradeoffs, maintainability, test review | `ub-quality` |
| Creating or editing any part of a skill | `ub-authoring` |
| Hook or MCP host configuration | `ub-customizations` |
| Python behavior, typing, runtime or tools | `ub-python` |
| TypeScript compiler, module or package contracts | `ub-ts` |
| Vue component/reactivity behavior | `ub-vuejs` |
| Nuxt runtime, server routes, data or rendering | `ub-nuxt` |
| CSS cascade, layout or accessibility | `ub-css` |
| Tailwind integration, utilities or migration | `ub-tailwind` |

Mixed work can use multiple skills without loading every neighbor. A Nuxt stale
response bug may need Vue watcher knowledge and Nuxt async-data identity. A
Tailwind setup problem may need CSS cascade inspection. A description-only skill
edit does not need hook schemas or script guidance.

The optional `ub-teacher` explains code. An explanation request is not permission
to rewrite it. Negative cases matter too: a Markdown typo does not call for
framework modernization, test infrastructure, or an integration interview.
