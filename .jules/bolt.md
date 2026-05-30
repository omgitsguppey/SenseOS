## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.

## 2026-05-30 - Prevented N+1 PostgreSQL Inserts with Chunked Bulk Operations
**Learning:** In the Express backend, individual `INSERT INTO` loop calls generated massive overhead for array payloads due to independent database round-trips for every event. However, PostgreSQL enforces a strict limit of 65,535 parameters per query, preventing a naive single bulk insert.
**Action:** Implemented dynamic chunking (`Math.floor(65535 / columnsPerItem)`) coupled with multi-row parameter placeholders (e.g., `VALUES ($1, $2), ($3, $4)`) inside a unified transaction to securely optimize batch operations while respecting parameterized query boundaries.
