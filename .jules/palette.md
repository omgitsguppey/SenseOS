## 2024-05-25 - Custom File Upload Keyboard Accessibility
**Learning:** Using `hidden` class on custom `<input type="file">` elements removes them from the accessibility tree, making keyboard navigation impossible.
**Action:** Replace `hidden` with `sr-only` and add `focus-within:ring-2` to the wrapping `<label>` component to restore tab access while maintaining visual design.

## 2024-05-25 - Icon-only Buttons Missing Accessibility Attributes
**Learning:** Icon-only interactive elements in dynamic overlays often lack context for screen readers and miss visual focus states for keyboard users.
**Action:** Always add descriptive `aria-label` attributes to icon-only buttons/labels, and use `focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[color]` classes for proper keyboard focus indication.
