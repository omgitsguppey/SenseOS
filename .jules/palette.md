
## 2026-04-14 - Accessible File Uploads
**Learning:** Using `className="hidden"` on file inputs inside labels completely removes them from the accessibility tree and keyboard tab order, preventing screen reader users and keyboard navigators from accessing the upload functionality.
**Action:** Always use `className="sr-only"` for visually hiding file inputs. Add `focus-within:ring-2` (and similar focus styles) to the parent wrapping `<label>` so keyboard users receive visual feedback when the hidden input receives focus.
