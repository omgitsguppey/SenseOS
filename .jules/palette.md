## 2024-05-02 - Accessible File Inputs
**Learning:** Using `className="hidden"` (or `display: none`) on file inputs removes them from the accessibility tree, making them inaccessible to keyboard and screen reader users.
**Action:** Visually hide file inputs using `className="sr-only"` and apply `focus-within` styles to their parent wrapper (e.g., `<label>`) to preserve keyboard navigation and focus feedback.
