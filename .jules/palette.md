## 2024-03-21 - Accessible Custom Interactive Elements
**Learning:** Custom interactive elements (like `motion.div` acting as list items or buttons, and standard HTML `<button>` used as custom switches) lack native keyboard and screen reader support without explicit ARIA roles.
**Action:** Always add explicit ARIA roles (e.g., `role="button"`, `role="switch"`), dynamic states (`aria-checked`), and explicit keyboard event handlers (`onKeyDown` for `Enter`/`Space`) alongside `tabIndex={0}` and `focus-visible` utility classes to ensure full keyboard navigation parity with native elements.
