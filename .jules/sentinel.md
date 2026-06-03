## 2024-05-24 - Secure Error Handling API Responses
**Vulnerability:** Information Exposure (CWE-200). Express API endpoints returned `res.status(500).json({ error: error.message })`.
**Learning:** Returning `error.message` on 500 status codes directly to clients exposes sensitive internal details like stack traces or database errors, which can aid malicious actors in understanding system internals.
**Prevention:** Always implement a generic catch-all error response (e.g., `res.status(500).json({ error: 'Internal server error' })`) and rely exclusively on server-side logging (`console.error`) to capture the actual error details for debugging.
## 2026-03-30 - Missing Authentication & Authorization in Backend Proxy Endpoints\n**Vulnerability:** The `/api/admin/users/:uid/role` endpoint accepted an unverified `idToken` from the client and proxied it directly to the Firestore REST API without checking if the token actually belonged to an administrator. This allowed any user with a valid Firebase Auth token to spoof the `idToken` header and update their own or other users' roles (Privilege Escalation) because the backend was effectively acting as a confused deputy, bypassing standard app-level admin checks.\n**Learning:** Relying purely on client-side routing (e.g., hiding UI elements) or assuming backend REST calls are automatically protected by Firestore rules is unsafe, especially if the backend simply forwards a raw token. Server-side validation is mandatory.\n**Prevention:** Admin backend endpoints must natively verify `idToken` via `getAuth().verifyIdToken()` AND explicitly query the database to check the user's role or email.

## 2024-05-24 - Server-Side Request Forgery via Client-Provided IDs
**Vulnerability:** An API endpoint (/api/admin/users/:uid/role) allowed clients to provide a projectId parameter, which the backend interpolated directly into a proxy fetch URL, enabling SSRF.
**Learning:** Trusting client-supplied identifiers to construct routing URLs allows attackers to target arbitrary databases or internal resources.
**Prevention:** Rely on the Firebase Admin SDK, which intrinsically routes based on the environment configuration, removing the need for client-provided IDs entirely.

## 2024-05-24 - Secure Authentication Error Handling
**Vulnerability:** Unhandled getAuth().verifyIdToken() promise rejections caused the server to return generic 500 errors instead of properly handling authentication failures.
**Learning:** Missing try/catch blocks around token verification leads to poor error handling and potential crashes on invalid tokens.
**Prevention:** Always wrap verifyIdToken in a dedicated try/catch block that returns a 401 Unauthorized response.
