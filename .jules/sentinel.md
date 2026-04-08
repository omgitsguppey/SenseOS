## 2024-05-24 - Secure Error Handling API Responses
**Vulnerability:** Information Exposure (CWE-200). Express API endpoints returned `res.status(500).json({ error: error.message })`.
**Learning:** Returning `error.message` on 500 status codes directly to clients exposes sensitive internal details like stack traces or database errors, which can aid malicious actors in understanding system internals.
**Prevention:** Always implement a generic catch-all error response (e.g., `res.status(500).json({ error: 'Internal server error' })`) and rely exclusively on server-side logging (`console.error`) to capture the actual error details for debugging.
## 2026-03-30 - Missing Authentication & Authorization in Backend Proxy Endpoints\n**Vulnerability:** The `/api/admin/users/:uid/role` endpoint accepted an unverified `idToken` from the client and proxied it directly to the Firestore REST API without checking if the token actually belonged to an administrator. This allowed any user with a valid Firebase Auth token to spoof the `idToken` header and update their own or other users' roles (Privilege Escalation) because the backend was effectively acting as a confused deputy, bypassing standard app-level admin checks.\n**Learning:** Relying purely on client-side routing (e.g., hiding UI elements) or assuming backend REST calls are automatically protected by Firestore rules is unsafe, especially if the backend simply forwards a raw token. Server-side validation is mandatory.\n**Prevention:** Admin backend endpoints must natively verify `idToken` via `getAuth().verifyIdToken()` AND explicitly query the database to check the user's role or email.
## 2024-05-27 - SSRF and Input Validation Unhandled Promise Rejection (DoS)
**Vulnerability:**
1. SSRF and Path Traversal risks via unvalidated `projectId` interpolated directly into Firebase REST API URLs in multiple `server.ts` routes.
2. Unhandled promise rejection / application crash risk via lack of type checking on `dataUrl` parameter before invoking `.includes(',')` string method in the `/api/upload` endpoint.
**Learning:**
1. Any user-supplied inputs used in backend `fetch` URLs must be validated or sanitized to prevent requests to unintended internal endpoints or modified URL structures.
2. Express endpoints often suffer from lack of runtime validation when consuming input from `req.body`, making them susceptible to runtime crashes if an unexpected data type (e.g. array/object instead of string) is passed and string methods are called on it without type safety.
**Prevention:**
1. Enforce strict input validation on all variables interpolated into URLs. Use regex constraints where possible (e.g., `^[a-z0-9-]+$`).
2. Always use `typeof param === 'string'` checks before calling string-specific methods on user input in JavaScript/TypeScript endpoints to prevent runtime exceptions and potential DoS.
