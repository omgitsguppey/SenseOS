## 2024-05-18 - Accessible File Upload Buttons
**Learning:** Custom file upload buttons implemented by hiding the `<input type="file">` with `hidden` or `display: none` completely break keyboard accessibility and focus navigation.
**Action:** Instead of `hidden`, use `sr-only` on the `<input>` so it remains focusable by screen readers and keyboards, and add a `focus-within:ring-2` class to its parent `<label>` to display a visible focus indicator when the invisible input receives keyboard focus.
