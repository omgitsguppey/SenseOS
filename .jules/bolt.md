## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.

## 2026-04-05 - Single-pass filtering
**Learning:** Chained array `.filter()` and object key mapping (`Object.keys()`) inside high-frequency `useMemo` blocks (like search filtering of large media libraries) causes redundant iterations and unnecessary array memory allocations, harming performance during UI interactions.
**Action:** Refactor chained `.filter()` and `.map()` calls into a single-pass `for` loop, using `for...in` instead of `Object.keys()`, to minimize iterations and avoid intermediate arrays.
