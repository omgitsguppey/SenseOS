
## 2026-06-01 - Photos App Header Controls Accessibility
**Learning:** Icon-only buttons and file upload wrappers in dynamically rendered headers lack necessary screen reader context and visible keyboard focus states unless explicitly defined. Specifically, replacing `hidden` with `sr-only` on file inputs nested inside interactive labels is critical to maintain tab order while keeping the input visually hidden.
**Action:** Always ensure that `<label>` elements wrapping file inputs and raw `<button>` elements containing only icons receive `aria-label`, decorative icons receive `aria-hidden="true"`, and `focus-visible`/`focus-within` ring utilities are applied to make them usable by both screen reader and keyboard-only users.
