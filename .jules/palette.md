## 2024-05-06 - Fixing File Input Keyboard Navigation and ARIA Labels
**Learning:** In the Photos app, Framer Motion and custom styling on `<input type="file" className="hidden">` removed the input from the accessibility tree, making it impossible for keyboard users to focus the file upload interaction.
**Action:** Replaced `hidden` with `sr-only` and added `focus-within:ring-2 focus-within:ring-blue-500/50` to the wrapping `<label>` block, which natively proxies the click via the OS while restoring full keyboard tab navigation parity.
