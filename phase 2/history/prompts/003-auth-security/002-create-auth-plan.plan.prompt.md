---
id: 002
title: Create authentication architecture plan
stage: plan
date: 2026-01-15
surface: agent
model: claude-haiku-4-5-20251001
feature: 003-auth-security
branch: 003-auth-security
user: raza
command: /sp.plan
labels: ["plan","architecture","authentication","jwt","better-auth"]
links:
  spec: specs/003-auth-security/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/003-auth-security/plan.md
tests:
  - Architecture design documented with 6 phases
  - Technical decisions documented with rationale
  - JWT payload structure defined
  - Error handling rules specified
---

## Prompt

Create detailed architectural plan for authentication and security layer:

**Spec**: specs/003-auth-security/spec.md (8 user stories, 24 functional requirements)

**Goal**: Design complete authentication system using Better Auth (frontend) and JWT verification (backend)

**Architecture Decisions** (with rationale):
1. Shared JWT secret: Single BETTER_AUTH_SECRET for both frontend/backend
2. JWT structure: Includes user_id, email, exp, iat, signature
3. Error semantics: 401 for auth failures, 404 for cross-user access
4. Middleware verification: Centralized JWT validation in FastAPI
5. Stateless validation: Backend verifies signature only (no database lookup)
6. Token storage: httpOnly cookies or secure localStorage

**Frontend Requirements**:
- Better Auth configuration with JWT plugin enabled
- Signup/signin forms with email/password validation
- Secure token storage (httpOnly cookie or localStorage)
- API client interceptor for Bearer token attachment
- 401 error handling (redirect to login)

**Backend Requirements**:
- FastAPI middleware for JWT verification
- Signature verification using shared BETTER_AUTH_SECRET
- Token expiration validation
- User identity extraction to request context
- User ownership enforcement on all endpoints
- 404 response for cross-user access

**Configuration**:
- BETTER_AUTH_SECRET in environment variables
- JWT expiration: 7 days
- Algorithm: HS256 (HMAC-SHA256)
- No hardcoded secrets

## Response snapshot

Created comprehensive authentication architecture plan covering:

1. **6 Key Design Decisions** with rationale:
   - Shared JWT secret approach (frontend + backend coordination)
   - JWT payload structure (user_id, email, exp, iat)
   - 401/404 error semantics (auth vs authorization)
   - Middleware-based verification (centralized validation)
   - Stateless JWT validation (no backend token storage)
   - Token storage strategy (httpOnly cookies preferred)

2. **System Architecture**:
   - Frontend: Better Auth signup/signin → JWT issuance
   - API Client: Automatic Bearer token attachment
   - Middleware: JWT verification on all requests
   - Endpoints: User ownership enforcement with 404 for cross-user

3. **JWT Payload Structure**:
   - user_id: Unique user identifier
   - email: Human-readable identifier
   - exp: Expiration (7 days from issuance)
   - iat: Issued at timestamp
   - Signature: HMAC-SHA256 with BETTER_AUTH_SECRET

4. **Better Auth Configuration**:
   - JWT plugin enabled
   - BETTER_AUTH_SECRET as signing key
   - 7-day token expiration
   - Token issued on signup and signin

5. **Frontend API Client Pattern**:
   - Interceptor pattern for Bearer token attachment
   - Automatic token retrieval from secure storage
   - 401 error handling (clear token, redirect to login)
   - Retry logic after re-authentication

6. **FastAPI JWT Middleware**:
   - Extract Authorization: Bearer {token}
   - Verify signature with BETTER_AUTH_SECRET
   - Validate expiration (exp claim)
   - Extract user_id to request.state
   - Return 401 for any verification failure

7. **Protected Endpoint Pattern**:
   - Middleware handles JWT verification
   - Endpoint receives authenticated_user_id from request.state
   - Endpoint verifies URL user_id matches authenticated user
   - Returns 404 if mismatch (security by obscurity)
   - Proceeds with authorized business logic

8. **Error Handling**:
   - 401: Missing token, invalid signature, expired token
   - 404: Cross-user access (prevents user enumeration)
   - 500: Unexpected errors

9. **Implementation Phases**:
   - Phase 1: Better Auth setup (JWT plugin configuration)
   - Phase 2: Frontend API client (Bearer token interceptor)
   - Phase 3: FastAPI JWT middleware (signature validation)
   - Phase 4: Protected endpoint integration (ownership enforcement)
   - Phase 5: Testing & verification
   - Phase 6: Documentation

10. **Configuration Strategy**:
    - BETTER_AUTH_SECRET in environment variables
    - .env file gitignored
    - Supports secret rotation via environment updates
    - No code changes for secret rotation

11. **Security Considerations**:
    - Token signed with BETTER_AUTH_SECRET (prevents tampering)
    - 7-day expiration (limits token lifetime)
    - HTTPS in production (protects in transit)
    - httpOnly cookies (prevents XSS theft)
    - Stateless verification (scalable)

12. **Testing Strategy**:
    - Unit tests: JWT parsing, validation, signature verification
    - Integration tests: Signup, signin, token attachment, cross-user access
    - Manual tests: UI flows, token storage, expiration handling

## Outcome

- ✅ Impact: Architecture plan establishes clear authentication flow from frontend (Better Auth) to backend (JWT verification). Defines JWT payload structure, error semantics, middleware pattern, and configuration strategy. Enables independent frontend/backend development with shared JWT secret coordination.
- 🧪 Tests: Plan includes comprehensive testing strategy (unit, integration, manual)
- 📁 Files:
  - specs/003-auth-security/plan.md (created with 6 phases, 6 technical decisions)
  - history/prompts/003-auth-security/002-create-auth-plan.plan.prompt.md (PHR created)
- 🔁 Next prompts: `/sp.tasks` to break down into specific, actionable implementation tasks
- 🧠 Reflection: Plan successfully bridges frontend (Better Auth) and backend (JWT verification) with clear architecture, security patterns (401/404), and implementation phases. Shared JWT secret coordinates both systems. Stateless backend enables scalability. Ready for task-driven implementation.

## Evaluation notes (flywheel)

- Failure modes observed: None - plan covers all specification requirements with clear implementation strategy
- Graders run and results (PASS/FAIL): PASS - Architecture aligns with spec, security principles, and fastapi-backend-dev best practices
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed to task generation with `/sp.tasks` command
