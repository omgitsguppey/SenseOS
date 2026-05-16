## 2026-05-16 - Photos App Header Accessibility
**Learning:** Found a specific accessibility pattern where custom file upload buttons using `<input type="file" className="hidden">` wrapped in a `<label>` are completely skipped by keyboard navigation because `hidden` removes the element from the accessibility tree.
**Action:** Always use `sr-only` instead of `hidden` on file inputs within custom label buttons, and apply `focus-within` styles to the wrapping `<label>` to ensure keyboard accessibility.
