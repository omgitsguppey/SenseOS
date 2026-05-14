## 2024-05-14 - Keyboard Accessible File Uploads
**Learning:** In the Photos app, wrapping a `hidden` `<input type="file">` inside a stylized `<label>` breaks keyboard navigation because `display: none` elements cannot receive focus.
**Action:** Change the `<input>` class from `hidden` to `sr-only` so it remains focusable by browsers. Then, add `focus-within:ring-2` to the wrapping `<label>` so the visual focus indicator propagates to the visible custom UI.
