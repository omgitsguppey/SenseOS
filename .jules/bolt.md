## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.

## 2026-04-04 - $O(N)$ Array Searches in Renders
**Learning:** Performing $O(N)$ array searches (`.find()`) in high-frequency rendering components like `AppWindow` and `Dock` adds unnecessary computational overhead. While small datasets may not show immediate degradation, this pattern scales poorly and consumes extra CPU cycles on every render.
**Action:** Replace dynamic array `.find()` calls in render functions with $O(1)$ object lookups by deriving a record mapping (e.g., `appsById`) statically outside the component.
