## 2024-05-21 - Accessible Custom File Upload Buttons
**Learning:** Custom file upload buttons that use `display: none` (`hidden`) on the `<input type="file">` element break keyboard navigation, as the input can no longer receive focus.
**Action:** Change the `<input type="file">` class from `hidden` to `sr-only` so it remains keyboard-focusable but visually hidden, and add `focus-within:ring-2 focus-within:ring-blue-500/50 focus-within:outline-none` (with appropriate ring colors) to its wrapping `<label>` so keyboard users can see when the input is focused.
