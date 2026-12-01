# Authentication Specification

## 1. Authentication Mechanisms
The authentication subsystem provides secure session management for students across the FastAPI backend and React SPA frontend.

### 1.1 Credential Exchange & Tokens
- **Login Endpoint**: `POST /api/v1/auth/login` validates credentials against hashed passwords stored in PostgreSQL.
- **Access Token**: Returned in the JSON response body (`access_token`, `token_type: "bearer"`, `expires_in: 1800`), included by the client in the `Authorization: Bearer <token>` header for all authenticated requests.
- **Refresh Token Cookie**: Securely stored as an HTTP-only cookie (`refresh_token`) with the following security flags:
  - `HttpOnly: true` (prevents client-side script access)
  - `Secure: true` in production (requires HTTPS)
  - `SameSite: Lax` (mitigates CSRF vulnerabilities)

---

## 2. Token Lifecycle & Rotation
1. **Access Expiry**: When access tokens expire after 30 minutes, the client automatically calls `POST /api/v1/auth/refresh` sending the HTTP-only refresh cookie.
2. **Refresh Rotation**: The backend validates the refresh token, revokes it in PostgreSQL, issues a new refresh token cookie, and returns a fresh access token.
3. **Logout**: `POST /api/v1/auth/logout` revokes the active session token in the database and clears the refresh cookie.
