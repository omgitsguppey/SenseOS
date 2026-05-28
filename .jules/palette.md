## 2024-05-28 - Custom File Upload Keyboard Accessibility
**Learning:** Standard `hidden` classes on `<input type="file">` remove the element from the accessibility tree, making custom upload buttons completely unreachable via keyboard navigation.
**Action:** Use `sr-only` on the input instead, and add `focus-within:ring-2` (with contextual colors) to its wrapping `<label>` to maintain visual aesthetics while restoring full keyboard focus support.
