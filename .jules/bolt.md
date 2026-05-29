## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.

## 2024-05-29 - Chunked Bulk PostgreSQL Inserts
**Learning:** Batch operations in Express using `pg` suffer from N+1 query overhead if iterated, but naive bulk inserts risk hitting PostgreSQL's 65,535 maximum parameter limit.
**Action:** Replace N+1 query loops with chunked bulk `INSERT INTO ... VALUES (...)` statements with dynamic placeholders. Calculate chunk size via `Math.floor(65535 / columnsPerItem)`.
