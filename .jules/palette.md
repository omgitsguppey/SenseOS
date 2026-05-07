
## 2024-05-07 - File Input Accessibility Pattern
**Learning:** Using `className="hidden"` (or `display: none`) on `<input type="file">` removes them entirely from the accessibility tree, preventing screen readers and keyboard navigation from interacting with them, even if wrapped in a visible `<label>`.
**Action:** Use `className="sr-only"` on the file input to hide it visually but preserve accessibility, and apply `focus-within` styles (e.g., `focus-within:ring-2`) to its parent wrapper (like `<label>`) to ensure visible keyboard focus feedback.
