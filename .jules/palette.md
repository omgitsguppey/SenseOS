## 2024-03-20 - File Upload Button Keyboard Accessibility
**Learning:** Using `className="hidden"` on `<input type="file">` within a styled `<label>` completely removes the element from the accessibility tree, making it impossible to focus via keyboard navigation, breaking keyboard usability for uploads.
**Action:** Change the input class from `hidden` to `sr-only` so it remains focusable by screen readers and keyboards, and add `focus-within:ring-2` to the parent `<label>` to display a visible focus ring when the invisible input receives focus.
