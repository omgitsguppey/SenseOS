## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.

## 2026-04-13 - Static Array Derivations in Animation Frames
**Learning:** Deriving static state via array mapping, filtering, or chunking directly in the render body of components that drive physics-based animations (like Framer Motion swipe gestures) causes massive unnecessary CPU overhead and garbage collection. Since these arrays are re-computed on every single high-frequency animation frame, it can drop frame rates significantly.
**Action:** Always wrap static array derivations inside `React.useMemo()` (especially in components driving continuous animations or with high-frequency state updates) to prevent redundant re-evaluations and GC pressure.
