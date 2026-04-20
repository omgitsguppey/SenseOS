## 2024-05-18 - File Input Accessibility with `sr-only`

**Learning:** Using `className="hidden"` (or `display: none`) on file inputs removes them from the accessibility tree entirely, making them inaccessible to keyboard and screen reader users. This means users navigating with keyboards or screen readers cannot access or interact with the file upload functionality if the main trigger is the `input` hidden visually.
**Action:** Visually hide file inputs using `className="sr-only"` instead of `hidden`. Apply `focus-within` styling utilities to their parent wrapper (e.g., `<label focus-within:ring-2 focus-within:ring-blue-500>`) to ensure keyboard navigation focus feedback is preserved and styled appropriately.
