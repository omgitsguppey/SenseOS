## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.
## 2024-05-16 - O(1) Lookups & Render Optimization
**Learning:** Hoisting static array computations outside of React components and replacing O(N) array searches with O(1) object lookups significantly reduces unnecessary garbage collection pressure and layout shifts during high-frequency UI updates.
**Action:** Derive `appsById` (a Record mapping `appId` to app data) from static arrays and move static array generation outside of render functions.
