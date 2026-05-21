## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.
## 2026-05-21 - O(N) Array Searches in UI Components
**Learning:** Frequent array searches (`.find()`) in high-frequency rendering components like AppWindow and Dock can become a bottleneck as the number of elements grows. While currently small, an O(N) lookup pattern inside a render cycle is an anti-pattern.
**Action:** Replace $O(N)$ array searches with $O(1)$ object lookups. Derive a record mapping (e.g., `appsById`) from static arrays at module load time to facilitate this optimization.
