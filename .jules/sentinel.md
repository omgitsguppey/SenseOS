## 2024-05-24 - Secure Error Handling API Responses
**Vulnerability:** Information Exposure (CWE-200). Express API endpoints returned `res.status(500).json({ error: error.message })`.
**Learning:** Returning `error.message` on 500 status codes directly to clients exposes sensitive internal details like stack traces or database errors, which can aid malicious actors in understanding system internals.
**Prevention:** Always implement a generic catch-all error response (e.g., `res.status(500).json({ error: 'Internal server error' })`) and rely exclusively on server-side logging (`console.error`) to capture the actual error details for debugging.

## 2026-03-30 - Missing Authentication & Authorization in Backend Proxy Endpoints
**Vulnerability:** The `/api/admin/users/:uid/role` endpoint accepted an unverified `idToken` from the client and proxied it directly to the Firestore REST API without checking if the token actually belonged to an administrator. This allowed any user with a valid Firebase Auth token to spoof the `idToken` header and update their own or other users' roles (Privilege Escalation) because the backend was effectively acting as a confused deputy, bypassing standard app-level admin checks.
**Learning:** Relying purely on client-side routing (e.g., hiding UI elements) or assuming backend REST calls are automatically protected by Firestore rules is unsafe, especially if the backend simply forwards a raw token. Server-side validation is mandatory.
**Prevention:** Admin backend endpoints must natively verify `idToken` via `getAuth().verifyIdToken()` AND explicitly query the database to check the user's role or email.

## 2026-05-24 - VerifyIdToken Error Handling
**Vulnerability:** The server makes calls to `getAuth().verifyIdToken(idToken)` but doesn't wrap the calls in a `try...catch` block *inside* the route handler's main execution flow that specifically handles the authentication error to return a secure 401 response. Instead, it relies on the outer `try...catch`, which throws a 500 error for invalid tokens!
**Learning:** This is documented in memory: "Security Convention: Always wrap Firebase `getAuth().verifyIdToken()` calls in a `try...catch` block within Express async route handlers... The catch block should securely return a `401 Unauthorized` response."

## 2026-05-24 - Server-Side Request Forgery via Proxy Fetch
**Vulnerability:** The server used to proxy requests to the Firestore REST API by taking a client-supplied `projectId` variable in the `req.body` and placing it directly into the URL (e.g. `https://firestore.googleapis.com/v1/projects/${projectId}/...`). This is an SSRF vulnerability; an attacker could potentially pass different project IDs, or malformed data resulting in unexpected path interpolation to query internal networks or different datasets.
**Learning:** This reinforces the memory: "Security Convention: When refactoring insecure backend `fetch` proxy endpoints, replace them entirely with equivalent Firebase Admin SDK calls... ensure you also completely remove the previously required vulnerability-inducing parameters (e.g., `projectId`) from the endpoint's expected input".
**Prevention:** Avoid manually constructing URLs using client-provided parameters to call Google APIs. Use the official Firebase Admin SDK directly, which implicitly handles backend project routing configuration.
