## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.

## 2024-05-06 - Optimize App Lookups & Derivations
**Learning:** $O(N)$ array searches (`.find()`) in high-frequency rendering components like AppWindow and Dock, as well as repetitive filtering during render in HomeScreen, cause unnecessary overhead. Even with small arrays, these stack up.
**Action:** Pre-compute an `appsById` $O(1)$ lookup map from the static `apps` array on module load, and replace `.find()` usage with property access. Additionally, hoist static array derivations (like `gridApps = apps.filter(...)`) outside of React components so they run once rather than on every render.
