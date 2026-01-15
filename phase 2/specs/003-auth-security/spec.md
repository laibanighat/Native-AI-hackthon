# Feature Specification: Authentication & API Security (Better Auth + JWT)

**Feature Branch**: `003-auth-security`
**Created**: 2026-01-15
**Status**: Draft
**Input**: Define secure authentication and authorization layer using Better Auth (frontend) and JWT verification (backend)

## Overview

This specification defines the complete authentication and authorization system for the multi-user todo application. The system uses Better Auth on the frontend for user signup/signin with JWT token issuance, and FastAPI middleware on the backend to verify JWT tokens and enforce user ownership. All API endpoints require valid authentication, and users can only access/modify their own data.

## User Scenarios & Testing

### User Story 1 - User Signup via Better Auth (Priority: P1)

A new user creates an account through the frontend signup form using Better Auth. The signup process validates email and password, creates a user record, and issues a JWT token.

**Why this priority**: Foundation for authentication system. Without signup, no users can be created.

**Independent Test**: Can be fully tested by completing signup form, receiving JWT token, and storing session.

**Acceptance Scenarios**:

1. **Given** signup form is displayed, **When** user enters valid email and password, **Then** account is created and JWT token is issued
2. **Given** signup form receives valid data, **When** user submits, **Then** Better Auth creates user and frontend stores JWT securely
3. **Given** user attempts signup with existing email, **When** form is submitted, **Then** error message shows "Email already registered"
4. **Given** user enters invalid email format, **When** form is submitted, **Then** validation error shows "Invalid email format"
5. **Given** user enters weak password, **When** form is submitted, **Then** error message shows "Password must be at least 8 characters"
6. **Given** signup completes successfully, **When** user is redirected, **Then** dashboard is accessible (authenticated)

---

### User Story 2 - User Signin via Better Auth (Priority: P1)

An existing user signs in through the frontend using email and password. Better Auth verifies credentials, creates a session, and issues a JWT token.

**Why this priority**: Core authentication flow. Users must be able to sign in to use the application.

**Independent Test**: Can be fully tested by entering valid credentials, receiving JWT, and accessing protected endpoints.

**Acceptance Scenarios**:

1. **Given** signin form is displayed, **When** user enters correct email and password, **Then** authentication succeeds and JWT token is issued
2. **Given** signin form receives valid credentials, **When** user submits, **Then** session is created and stored securely
3. **Given** user enters incorrect password, **When** form is submitted, **Then** error message shows "Invalid email or password"
4. **Given** user enters non-existent email, **When** form is submitted, **Then** error message shows "Invalid email or password" (no user enumeration)
5. **Given** JWT token is issued on signin, **When** token is received, **Then** frontend stores it for subsequent API requests
6. **Given** user successfully signs in, **When** dashboard loads, **Then** all API requests include JWT token

---

### User Story 3 - JWT Token Attachment to API Requests (Priority: P1)

Frontend automatically includes JWT token in the Authorization header for all API requests to protected endpoints.

**Why this priority**: Core requirement. Without token attachment, backend cannot authenticate requests.

**Independent Test**: Can be fully tested by making API request with/without token and verifying correct behavior.

**Acceptance Scenarios**:

1. **Given** user is authenticated with JWT token, **When** frontend makes GET /api/v1/{user_id}/tasks request, **Then** Authorization header includes "Bearer {token}"
2. **Given** authenticated request is sent, **When** request includes valid JWT in Authorization header, **Then** backend receives and processes token
3. **Given** API request is made without token, **When** Authorization header is missing, **Then** backend returns 401 Unauthorized
4. **Given** API request includes invalid token, **When** token fails verification, **Then** backend returns 401 Unauthorized
5. **Given** user signs out, **When** token is cleared from frontend, **Then** subsequent API requests return 401 Unauthorized
6. **Given** token has expired, **When** API request is made with expired token, **Then** backend returns 401 Unauthorized

---

### User Story 4 - Backend JWT Verification (Priority: P1)

FastAPI backend implements middleware to verify JWT tokens, extract user identity, and enforce authentication on protected endpoints.

**Why this priority**: Core backend requirement. Without verification, authentication is meaningless.

**Independent Test**: Can be fully tested by sending valid/invalid tokens and verifying correct responses.

**Acceptance Scenarios**:

1. **Given** backend receives API request with valid JWT, **When** middleware processes request, **Then** token is verified using shared secret
2. **Given** JWT token is valid, **When** middleware decodes token, **Then** user_id is extracted and attached to request context
3. **Given** backend receives request without Authorization header, **When** middleware checks for token, **Then** 401 Unauthorized is returned
4. **Given** request includes invalid JWT signature, **When** middleware verifies token, **Then** 401 Unauthorized is returned
5. **Given** JWT token is expired, **When** middleware verifies expiration, **Then** 401 Unauthorized is returned
6. **Given** valid JWT is verified, **When** request proceeds to endpoint, **Then** authenticated user_id is available in endpoint handler

---

### User Story 5 - User Ownership Enforcement on API Endpoints (Priority: P1)

All API endpoints verify that the authenticated user (from JWT) matches the resource owner before allowing access or modification.

**Why this priority**: Critical security requirement. Without ownership checks, users can access other users' data.

**Independent Test**: Can be fully tested by attempting to access another user's resource and verifying 404 response.

**Acceptance Scenarios**:

1. **Given** authenticated user A attempts GET /api/v1/user_A/tasks, **When** request is processed, **Then** only user A's tasks are returned
2. **Given** authenticated user A attempts GET /api/v1/user_B/tasks, **When** request is processed, **Then** 404 Not Found is returned (no data leakage)
3. **Given** authenticated user attempts to create task, **When** POST /api/v1/{user_id}/tasks is called, **Then** {user_id} must match JWT user_id
4. **Given** authenticated user A attempts PUT /api/v1/user_B/tasks/{task_id}, **When** request is processed, **Then** 404 Not Found is returned (ownership verification)
5. **Given** user attempts to update a task, **When** JWT user_id does not match resource owner, **Then** 404 is returned (not 403 - security by obscurity)
6. **Given** authenticated user deletes their task, **When** DELETE /api/v1/user_id/tasks/{id} is called with valid JWT, **Then** task is deleted and 204 is returned

---

### User Story 6 - Signed Out State and Session Termination (Priority: P1)

User can sign out, clearing session and JWT token from frontend. Subsequent requests without valid token return 401.

**Why this priority**: Essential security control. Users must be able to invalidate their session.

**Independent Test**: Can be fully tested by signing out and attempting API request.

**Acceptance Scenarios**:

1. **Given** authenticated user clicks "Sign Out", **When** logout action is triggered, **Then** JWT token is cleared from frontend storage
2. **Given** token is cleared, **When** API request is attempted, **Then** Authorization header is missing or empty
3. **Given** request is made after logout, **When** backend receives request without token, **Then** 401 Unauthorized is returned
4. **Given** user signs out, **When** they navigate to task dashboard, **Then** they are redirected to login page
5. **Given** localStorage or sessionStorage contains old token, **When** logout completes, **Then** token is completely removed
6. **Given** session is terminated, **When** user tries to use token from before logout, **Then** token is invalid (revoked)

---

### User Story 7 - Token Expiration and Refresh (Priority: P2)

JWT tokens have a configured expiration time (e.g., 7 days). Expired tokens are rejected by backend. Basic token refresh may be implemented.

**Why this priority**: Important security practice. Limits impact of compromised tokens.

**Independent Test**: Can be fully tested by verifying expired token rejection.

**Acceptance Scenarios**:

1. **Given** JWT token is issued, **When** token exp claim is set, **Then** expiration time is 7 days from issuance
2. **Given** token is expired, **When** API request is made with expired token, **Then** backend returns 401 Unauthorized with "token expired" message
3. **Given** user's session is about to expire, **When** frontend detects approaching expiration, **Then** refresh token flow can be triggered (if implemented)
4. **Given** expired token is received, **When** backend verifies token, **Then** token is rejected before any business logic executes

---

### User Story 8 - Secure Configuration and Secret Management (Priority: P1)

JWT secret, token expiration, and other auth config stored in environment variables, never hardcoded in code.

**Why this priority**: Critical security requirement. Hardcoded secrets are high-risk vulnerability.

**Independent Test**: Can be fully tested by verifying no secrets in code/specs.

**Acceptance Scenarios**:

1. **Given** authentication system is configured, **When** code and specs are reviewed, **Then** no JWT secret is hardcoded
2. **Given** application starts, **When** it reads configuration, **Then** BETTER_AUTH_SECRET is loaded from environment variable
3. **Given** environment variable is missing, **When** application starts, **Then** error is raised and application fails safely
4. **Given** .env file contains sensitive secrets, **When** code is committed, **Then** .env is never committed (in .gitignore)
5. **Given** backend and frontend both use JWT, **When** secret is configured, **Then** both use same BETTER_AUTH_SECRET value
6. **Given** application is deployed, **When** JWT secret is updated, **Then** new value is set via environment variables (not code change)

---

### Edge Cases

- What happens when JWT token is modified (tampered) before being sent to backend?
- How does the system handle clock skew between frontend and backend?
- What happens if user's email is used in JWT but email changes?
- How does the system handle concurrent requests with different tokens?
- What happens if Better Auth server is temporarily unavailable?
- How does the system handle rate limiting on login attempts?

## Requirements

### Functional Requirements

- **FR-001**: Better Auth must be configured in Next.js frontend with JWT plugin enabled
- **FR-002**: Signup endpoint creates user and issues JWT token containing user identifier
- **FR-003**: Signin endpoint validates credentials and issues JWT token on success
- **FR-004**: JWT token includes user_id claim that uniquely identifies the user
- **FR-005**: JWT token includes exp (expiration) claim set to 7 days from issuance
- **FR-006**: Frontend must store JWT token securely (httpOnly cookie or secure storage)
- **FR-007**: Frontend must attach JWT token to all API requests in Authorization: Bearer {token} header
- **FR-008**: FastAPI backend must implement JWT verification middleware
- **FR-009**: Backend middleware must verify JWT signature using shared BETTER_AUTH_SECRET
- **FR-010**: Backend middleware must reject requests with missing Authorization header (401 Unauthorized)
- **FR-011**: Backend middleware must reject requests with invalid JWT signature (401 Unauthorized)
- **FR-012**: Backend middleware must reject requests with expired JWT tokens (401 Unauthorized)
- **FR-013**: Backend middleware must extract user_id from JWT claims and attach to request context
- **FR-014**: All protected API endpoints must verify JWT is present and valid before processing
- **FR-015**: All API endpoints must verify authenticated user_id matches resource owner (URL user_id)
- **FR-016**: Cross-user access attempts must return 404 Not Found (not 403 Forbidden - security by obscurity)
- **FR-017**: Invalid access must not indicate whether resource exists or belongs to someone else
- **FR-018**: Signout endpoint must clear JWT token from frontend (frontend responsibility)
- **FR-019**: After signout, API requests without valid token must return 401 Unauthorized
- **FR-020**: BETTER_AUTH_SECRET must be stored in environment variable, never hardcoded
- **FR-021**: Backend and frontend must use identical BETTER_AUTH_SECRET for token verification
- **FR-022**: Unauthenticated requests to protected endpoints return 401 with error message
- **FR-023**: Expired tokens return 401 with "token expired" or similar message
- **FR-024**: System must prevent token replay attacks via signature verification

### Key Entities

- **JWT Token**: Contains user_id, exp (expiration), iat (issued at), signature. Signed using BETTER_AUTH_SECRET.
- **AuthenticationContext**: Attached to each request, contains verified user_id extracted from JWT.
- **BetterAuthSession**: Created on signup/signin, contains JWT token and session metadata.

## Success Criteria

### Measurable Outcomes

- **SC-001**: 100% of protected API endpoints require valid JWT token
- **SC-002**: Requests without JWT token return 401 Unauthorized
- **SC-003**: Requests with invalid JWT signature return 401 Unauthorized
- **SC-004**: Requests with expired JWT return 401 Unauthorized
- **SC-005**: User A cannot access User B's tasks (0% cross-user data leakage)
- **SC-006**: Signup creates user account and issues JWT within 1 second
- **SC-007**: Signin validates credentials and issues JWT within 1 second
- **SC-008**: JWT token attachment adds <10ms latency to API requests
- **SC-009**: Token verification on backend completes within 50ms
- **SC-010**: User can sign out and subsequent requests fail with 401
- **SC-011**: All 8 user stories independently testable without manual token manipulation
- **SC-012**: Zero hardcoded secrets in code or specification files

## Assumptions

1. **Better Auth Availability**: Better Auth service is accessible and configured for JWT issuance
2. **Shared Secret Management**: BETTER_AUTH_SECRET is securely distributed to frontend and backend via environment variables
3. **HTTPS in Production**: Token transmission occurs over HTTPS in production (TLS protects token in transit)
4. **Clock Synchronization**: Frontend and backend have synchronized clocks (NTP) for exp validation
5. **No Token Storage on Backend**: Backend does not store tokens in database (stateless JWT validation)
6. **Single Sign-On**: No SSO integration; authentication is per-application
7. **No Refresh Token Rotation**: Refresh tokens use simple expiration (not rotated on each use)
8. **User ID Immutability**: User ID never changes after account creation (email may change but ID is stable)

## Out of Scope

- Role-based access control (admin, moderator, etc.)
- Permissions beyond user ownership
- Password reset or account recovery flows
- Email verification for signup
- Two-factor authentication (2FA)
- Social login (OAuth, Google, GitHub)
- Token revocation lists (blacklist/whitelist)
- Rate limiting on authentication endpoints
- Account lockout after failed attempts
- Audit logging of authentication events
- Session management beyond JWT expiry
- Single sign-on (SSO) integration

## Dependencies

- **Better Auth**: Frontend authentication framework with JWT support
- **FastAPI**: Backend web framework
- **PyJWT**: Python library for JWT verification
- **Next.js**: Frontend framework
- **Environment Variables**: .env file for BETTER_AUTH_SECRET

## Next Steps

1. Run `/sp.clarify` if any requirements need clarification
2. Run `/sp.plan` to generate architectural plan for auth layer
3. Run `/sp.tasks` to break down into specific implementation tasks
4. Run `/sp.implement` to generate all authentication code
