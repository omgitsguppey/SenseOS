## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.

## 2024-05-18 - Component-Level Array Search & Allocation Bottlenecks
**Learning:** Using `array.find()` to locate static reference data (like App definitions) inside high-frequency render components (like `AppWindow` or `Dock`) incurs unnecessary O(N) penalties that compound during rapid re-renders. Furthermore, deriving filtered arrays (like `apps.filter(...)`) within the component body forces redundant memory allocations on every frame of a React animation.
**Action:** Always derive static lookup records (`appsById: Record<string, App>`) once at module initialization to enable O(1) property access, and strictly hoist immutable array derivations outside of React component functions to compute them precisely once.
