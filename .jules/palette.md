## 2025-03-09 - Accessible File Inputs

**Learning:** Using `className="hidden"` (or `display: none`) on file inputs removes them from the accessibility tree, making them inaccessible to keyboard and screen reader users.

**Action:** Visually hide file inputs using `className="sr-only"` and apply `focus-within:ring-2 focus-within:ring-blue-500` styles to their parent wrapper (e.g., `<label>`) to preserve keyboard navigation and focus feedback.
