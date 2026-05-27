## 2024-05-27 - Custom File Upload Keyboard Accessibility
**Learning:** Hiding file inputs with `display: none` (`hidden`) breaks keyboard accessibility.
**Action:** Change the `<input type="file">` class to `sr-only` and add `focus-within` styles to its wrapping `<label>`.
