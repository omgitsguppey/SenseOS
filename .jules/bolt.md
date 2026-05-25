## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.
## 2026-05-25 - Replace O(N) array searches with O(1) Object Lookups in App Rendering
**Learning:** High-frequency rendering components like `AppWindow` and `Dock` trigger repeated $O(N)$ lookups (`.find()`) against static arrays when reconciling state to data mapping. Even for small datasets (~18 apps), this incurs unnecessary loop overhead.
**Action:** Pre-compute mappings (e.g., `appsById` Record) during initial module evaluation. Replace dynamic `.find()` calls in React components with $O(1)$ property access on the derived object map to bypass loop iterations entirely.
