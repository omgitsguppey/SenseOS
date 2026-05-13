
## 2026-05-13 - Photos App Dynamic Header Accessible Labels
**Learning:** Utility icon buttons within dynamic, absolute-positioned overlay headers (like the iOS-style navigation in the Photos app) often miss ARIA labels, making critical functions like "Clear Search", "Upload", and "Options" inaccessible to screen readers.
**Action:** Always verify that icon-only buttons (`<button>`, `<label>`) within complex layout components have clear `aria-label` attributes to ensure keyboard and screen reader accessibility.
