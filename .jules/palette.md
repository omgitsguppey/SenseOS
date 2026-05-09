## 2026-05-09 - Accessible File Uploads
**Learning:** Using `display: hidden` on file inputs removes them from the accessibility tree, making them completely inaccessible to keyboard and screen reader users. This was the case in `PhotosApp.tsx`.
**Action:** Always visually hide file inputs using `sr-only` and add `focus-within:ring` styles to their parent wrapper (like the `<label>`) to preserve keyboard navigation and focus feedback. Also ensure to add a visually hidden `<span className="sr-only">` to announce the action to screen readers.
