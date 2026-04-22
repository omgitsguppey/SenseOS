## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.

## 2026-04-22 - [SQL N+1 Query Resolution via Batch Chunking]
**Learning:** Found an N+1 query issue in the Express backend PostgreSQL telemetry mapping where multiple `INSERT` queries for analytics (events and metrics) were executed inside of a loop. Because PG requires mapping limits, chunking 1000 items is safest and allows single multi-row `INSERT` operations while escaping bounds nicely.
**Action:** Always batch batch relational database `INSERT` commands when mapping lists inside loop loops, especially arrays containing telemetry / logging logs inside analytics ingestion API endpoints. Ensure you properly apply $ parameter scaling up to limits dynamically.
