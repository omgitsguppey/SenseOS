## 2024-05-24 - Accessible File Uploads
**Learning:** Using `hidden` (display: none) on `<input type="file">` makes it entirely unreachable by keyboard navigation. Wrapping it in a label and adding `sr-only` instead allows it to remain in the tab order, while `focus-within:ring-2` on the label creates a visible focus state.
**Action:** Use `sr-only` on inputs and `focus-within` on their wrapping labels for accessible custom upload buttons.
