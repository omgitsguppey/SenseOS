## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.
## 2026-05-19 - O(1) Lookups & Hoisting Computations
**Learning:** High-frequency rendering components (`AppWindow`, `HomeScreen`, `Dock`) were recalculating static arrays (filtering, chunking) and performing O(N) array searches (`.find()`) during every render cycle. This causes unnecessary garbage collection pressure and layout shifts.
**Action:** Replace $O(N)$ `.find()` lookups with an $O(1)$ `appsById` map. Hoist static array computations completely outside of React component render functions so they are evaluated exactly once per module load.
