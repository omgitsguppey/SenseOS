## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.

## 2026-05-07 - O(1) App Lookups in High-Frequency Render Paths
**Learning:** Re-evaluating `apps.find(a => a.id === id)` repeatedly during React renders (e.g., in `AppWindow` or `Dock`) causes unnecessary O(N) iterations. While small, this array traversal adds up in animation frames or high-frequency state updates.
**Action:** Replace $O(N)$ array searches (`.find()`) in rendering components with $O(1)$ object lookups. Derive maps like `appsById` from static data arrays outside of React components and use them for instantaneous ID resolution.
