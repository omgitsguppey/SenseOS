
## 2024-05-20 - Add ARIA labels to icon-only buttons in Photos App
**Learning:** Absolute positioned icon-only utility buttons within iOS-style dynamic header navigations often lack semantic descriptions, rendering them inaccessible to screen readers.
**Action:** Always add explicit `aria-label` attributes to custom icon-only `<button>` implementations, especially in highly visual/animated layout contexts.
