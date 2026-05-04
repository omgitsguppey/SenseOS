## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.

## 2026-05-04 - Static Array Hoisting & $O(1)$ Lookups
**Learning:** Static arrays like `apps` and `dockApps` in `src/data/apps.ts` were being mapped and searched using $O(N)$ `.find()` and `.filter()` operations directly inside high-frequency rendering components (`AppWindow`, `Dock`, `HomeScreen`). Recomputing these constant arrays (e.g. creating grid pages for swipeable views) during every render pass causes redundant allocations and hurts animation performance.
**Action:** Always compute an `appsById` $O(1)$ dictionary lookup for static arrays. Hoist constant array derivations (e.g., mapping, filtering, or slicing static data) completely outside of React component functions so they compute only once on module load.
