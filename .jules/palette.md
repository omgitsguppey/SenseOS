## 2024-05-18 - Accessible File Upload Inputs
**Learning:** Using `className="hidden"` on an `<input type="file">` prevents it from receiving keyboard focus. Custom file upload buttons wrapped in a `<label>` need to use `sr-only` on the input and `focus-within:ring-2` on the label to be keyboard accessible while maintaining their custom design.
**Action:** When styling custom file upload inputs, change the input class from `hidden` to `sr-only` and add `focus-within` styles to its wrapping `<label>`.
