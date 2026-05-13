## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.
## 2024-05-13 - Component Render Loop Array Computations
**Learning:** Performing multiple iterations of filtering/mapping on static data arrays (e.g. `apps.filter(app => !dockApps.includes(app.id))`) inside high-frequency UI components like `HomeScreen` during swipe interactions incurs unnecessary garbage collection pressure and layout shifts.
**Action:** Always hoist static array derivations completely outside of React component render functions so they are computed exactly once per module load.
