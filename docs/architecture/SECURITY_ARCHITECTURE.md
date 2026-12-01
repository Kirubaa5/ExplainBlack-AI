# Security Architecture Specification

## 1. Authentication & Session Management
The `auth` module secures student sessions using industry-standard cryptographic practices:
- **JWT Access Tokens**: Short-lived (30 minutes) JSON Web Tokens signed with a secure secret key, transmitted via HTTP headers (`Authorization: Bearer <token>`).
- **Refresh Token Cookie Rotation**: Long-lived (7 days) refresh tokens stored in HTTP-only, secure, SameSite=Lax cookies to prevent XSS and CSRF vulnerabilities.
- **CSRF & CORS Protection**: Strict CORS middleware configured for allowed client origins (`http://localhost:5173`), accompanied by anti-CSRF token verification on state-changing requests.

---

## 2. Privacy & Data Retention Policy
- **Audio Cleanup**: `privacy_retention_audio = false`. Raw student voice recordings are transmitted securely over TLS, transcribed via OpenAI Whisper, and immediately purged from temporary storage. No audio files are permanently persisted.
- **Hosted Transfer Consent**: `hosted_transfer_consent_required = true`. First-time users must explicitly consent to hosted AI transfer for text and voice evaluations.
- **Temporary Cleanup**: Automated background sweeps purge abandoned temporary session artifacts and expired database leases.

---

## 3. Resource Ownership & Authorization
- **UUID Resource Isolation**: All database resources (sessions, assessments, challenges, analytics) are identified by UUID v4 identifiers and explicitly bound to a student `user_id`.
- **Ownership Verification Middleware**: Every API request referencing a resource ID verifies that the authenticated user owns the resource before executing business logic, preventing unauthorized cross-student data access.
