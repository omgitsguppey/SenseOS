## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.

## 2026-04-17 - Static Data Hoisting
**Learning:** Using `useMemo` for data that relies entirely on static, module-level variables (e.g. static configuration arrays) introduces unnecessary React hook overhead.
**Action:** Always hoist derivations of purely static data completely outside of the React component body to compute them once upon module initialization, avoiding both re-computation and `useMemo` overhead.
