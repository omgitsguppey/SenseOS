## 2024-05-24 - Accessible File Upload Inputs
**Learning:** Using `className="hidden"` (or `display: none`) on file inputs removes them from the accessibility tree, making them inaccessible to keyboard and screen reader users.
**Action:** Visually hide file inputs using `className="sr-only"` and apply `focus-within` styles (e.g., `focus-within:ring-2`) to their parent wrapper (like `<label>`) to preserve keyboard navigation, semantic meaning, and visible focus feedback.
