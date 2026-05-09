## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.

## 2025-02-18 - Replacing Array .find() with O(1) Lookups in React
**Learning:** $O(N)$ array searches (`.find()`) in high-frequency rendering components like `AppWindow` and `Dock` can add unnecessary overhead. The project can derive an `appsById` Record map from static arrays to facilitate $O(1)$ lookups.
**Action:** Always derive lookup dictionaries from constant arrays and export them for usage in component renders instead of using array iteration methods inside the component body.
