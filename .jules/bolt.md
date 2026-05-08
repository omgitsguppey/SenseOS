## 2026-04-04 - Granular Zustand Subscriptions
**Learning:** Destructuring entire Zustand stores (e.g. `const { processes } = useOSStore()`) causes unnecessary application-wide React re-renders on ANY state change, degrading UI performance during rapid state updates. Early bailouts returning the `state` reference itself in setter callbacks prevent listeners from firing when no updates occurred.
**Action:** Always use targeted atomic selectors (e.g. `useOSStore(state => state.processes)`) and ensure mutative actions return the existing state if the mutation logic yields a no-op result.
## 2026-05-08 - Fast App Configuration Lookups
**Learning:** React component renders in systems using `Array.find` for static configuration lookups create O(N) operations within the render path. In highly dynamic UIs (like an OS Dock or App Window), this redundant O(N) work reduces performance and wastes CPU cycles even on static arrays.
**Action:** Replace `O(N)` `array.find()` operations during frequent component renders with `O(1)` object map lookups (e.g., creating a `Record<id, Config>` dictionary via `Object.fromEntries` at module load time).
