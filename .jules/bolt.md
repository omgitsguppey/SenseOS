## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.

## 2026-05-22 - $O(1)$ Hash Map Lookups in React Renders
**Learning:** High-frequency rendering components (like `AppWindow` and `Dock`) that use $O(N)$ array searches (`.find()`) on static arrays during render cycles can cause unnecessary performance overhead and frame drops during animations. Pre-computing a dictionary lookup map at the module level prevents this.
**Action:** Replace $O(N)$ array searches (`.find()`) in high-frequency rendering components with $O(1)$ object lookups. The project derives `appsById` (a Record mapping `appId` to app data) from the static `apps` array in `src/data/apps.ts` to facilitate this optimization in `AppWindow` and `Dock` components.
