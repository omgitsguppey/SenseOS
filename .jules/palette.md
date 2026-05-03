
## 2025-02-14 - Ensure Interactive Custom Components Have ARIA Roles and Keyboard Parity
**Learning:** When building custom interactive components like toggle switches or clickable rows using generic elements (like `div` or `motion.div`), they lack native keyboard interactivity and semantic meaning for screen readers. Simply adding an `onClick` handler is insufficient for full accessibility.
**Action:** Always add appropriate ARIA roles (e.g., `role="button"`, `role="switch"`), dynamic state attributes (`aria-checked`), and explicit keyboard event handlers (`onKeyDown` checking for `Enter` or Space) alongside `tabIndex={0}` and `focus-visible` styles to ensure true keyboard navigation and screen reader parity.
