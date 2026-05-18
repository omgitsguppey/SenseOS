## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.
## 2026-04-05 - O(1) Lookups in React Render Functions
**Learning:** High-frequency rendering components like `AppWindow` and `Dock` suffer measurable layout shift and GC lag when recalculating statically derived data using $O(N)$ operations (like `apps.find()`) during every render cycle.
**Action:** Replace $O(N)$ array searches with $O(1)$ object lookups. Hoist static array derivations completely outside the component render function (to the module level) to ensure they evaluate only once.
