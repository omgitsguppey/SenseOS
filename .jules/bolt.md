## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.
## 2026-05-27 - Batch Database Operations
**Learning:** Batching database queries using bulk `INSERT INTO ... VALUES (...)` with dynamically chunked parameters improves the throughput by eliminating N+1 loop round-trip query execution overhead to the PG pool. Postgres enforces a 65535 parameter limit so calculating dynamic chunk size `Math.floor(65535 / columnsPerItem)` is necessary for safe bulk parameter scaling.
**Action:** Always batch mass record inserts where the objects and schema are relatively flat. Calculate safe query batch limits.
