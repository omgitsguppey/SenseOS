## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.

## 2026-04-10 - Expensive static derivations inside high-frequency render loops
**Learning:** Performing static array mapping, filtering, or chunking directly in the component render body introduces severe CPU overhead when the component handles high-frequency events (like Framer Motion swipe gestures). These derivations force garbage collection on every frame of the animation.
**Action:** Always wrap static array derivations inside `React.useMemo()` (especially for arrays of configuration data like `apps` or `dockApps`) when the component contains fluid physics-based animations or high-frequency state updates.
