## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.

## 2026-05-05 - Optimize Static Dataset React Lookups with O(1) Maps
**Learning:** Using `$O(N)$` array searches (`Array.prototype.find()`) inside high-frequency React component render cycles (like `AppWindow` or `Dock`) creates unnecessary CPU overhead, especially since the source dataset (`apps`) is completely static.
**Action:** Pre-compute an `$O(1)$` lookup map (`Object.fromEntries(apps.map(...))`) once at module initialization, and replace all inline `array.find(id)` calls with direct map accesses (`appsById[id]`) to boost rendering performance.
