## 2024-11-20 - Custom Interactive Row Keyboard Parity
**Learning:** When using `<motion.div>` (or regular `<div>`) as a custom interactive row (like `SettingsRow`), relying only on `onClick` excludes keyboard-only users.
**Action:** Always ensure full keyboard parity by adding `role="button"`, `tabIndex={0}`, an explicit `onKeyDown` handler checking for `Enter` and `Space` to trigger the click action, and adding `focus-visible` utility classes for visual focus indication.
