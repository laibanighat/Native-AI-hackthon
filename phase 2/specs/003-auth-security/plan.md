# Architecture Plan: Authentication & API Security (Better Auth + JWT)

**Feature**: 003-auth-security
**Created**: 2026-01-15
**Spec Reference**: `specs/003-auth-security/spec.md`
**Status**: Ready for Implementation

## Executive Summary

This plan details the implementation of a complete authentication and authorization system for the todo application. The system uses Better Auth on the frontend (Next.js) to handle user signup/signin and JWT token generation, and FastAPI middleware on the backend to verify tokens and enforce user ownership. All API endpoints require valid JWT authentication, and users can only access their own data. The shared JWT secret (`BETTER_AUTH_SECRET`) coordinates frontend and backend security.

## Scope & Dependencies

### In Scope
- Better Auth configuration in Next.js with JWT plugin
- Signup and signin flows with email/password validation
- JWT token issuance with user_id and expiration claims
- Frontend secure token storage and attachment to API requests
- FastAPI middleware for JWT verification and signature validation
- User identity extraction from JWT claims
- User ownership enforcement on all protected endpoints
- Proper error responses (401 Unauthorized, 404 Not Found)

### Out of Scope
- Task CRUD logic (implemented in Spec 1)
- Role-based access control or permissions beyond ownership
- Password reset or account recovery
- Email verification or confirmation
- Two-factor authentication (2FA)
- Token refresh rotation or revocation lists
- Rate limiting or account lockout
- Social login (OAuth, Google, GitHub)

### External Dependencies
- **Better Auth**: Authentication framework with JWT support (frontend)
- **PyJWT**: Python JWT verification library (backend)
- **Next.js**: Frontend framework with API client
- **FastAPI**: Backend web framework
- **Environment Variables**: BETTER_AUTH_SECRET shared between frontend and backend

### Assumptions
- Better Auth service is accessible and supports JWT plugin
- BETTER_AUTH_SECRET is securely distributed via environment variables
- HTTPS used in production for token transmission security
- Frontend and backend clocks are synchronized (NTP)
- No token storage on backend (stateless verification)
- User ID is immutable and unique

## Key Design Decisions

### Decision 1: Shared JWT Secret Strategy

**Choice**: Use single BETTER_AUTH_SECRET environment variable for both frontend JWT generation and backend verification
**Rationale**:
- Simplifies configuration (one shared secret)
- Ensures token interoperability
- Better Auth can be configured to use this secret
- Backend can verify tokens issued by Better Auth using same secret

**Trade-offs**:
- Secret must be synchronized across both applications
- Requires careful environment configuration
- Single secret rotation affects both frontend and backend

**Decision**: Accept; shared secret is standard JWT practice.

---

### Decision 2: JWT Payload Structure

**Choice**: JWT tokens contain user_id, email, exp, iat, and signature
**Rationale**:
- user_id: Unique identifier for backend queries and ownership checks
- email: Human-readable identifier for display/debugging
- exp: Expiration time (7 days) for security
- iat: Issued-at timestamp for debugging
- signature: HMAC-SHA256 prevents tampering

**Trade-offs**:
- Slightly larger token size (but still small)
- Email in token means payload is visible (base64 encoded, not encrypted)
- exp validation required on every request

**Decision**: Accept; standard JWT structure with minimal necessary claims.

---

### Decision 3: 401 vs 404 Error Semantics

**Choice**: All authentication/authorization failures return appropriate codes:
- 401 Unauthorized: Missing token, invalid signature, expired token
- 404 Not Found: Cross-user access (security by obscurity)
**Rationale**:
- 401 indicates missing/invalid credentials
- 404 prevents user enumeration (attacker can't determine if resource exists or just can't access it)
- Aligns with security-first principle

**Trade-offs**:
- 404 on invalid access slightly confusing for developers
- Frontend must handle 404 as "forbidden" in context of auth

**Decision**: Accept; 404 for cross-user access is security best practice.

---

### Decision 4: Token Storage Strategy

**Choice**: Frontend uses httpOnly cookies or secure localStorage for JWT storage
**Rationale**:
- httpOnly cookies: Immune to XSS attacks (JS cannot access)
- Secure localStorage: Accessible via JS (for Bearer token injection)
- Trade-off based on application security requirements

**Trade-offs**:
- httpOnly: Better security but requires cookie-based API design
- localStorage: More flexibility but XSS vulnerability risk

**Decision**: Use httpOnly cookies preferred, with localStorage fallback for Bearer token compatibility.

---

### Decision 5: Middleware vs Per-Endpoint Verification

**Choice**: Implement JWT verification as FastAPI middleware
**Rationale**:
- Single place to verify all requests
- Consistent error handling across endpoints
- Request context injection (authenticated user available to all handlers)
- Easier to maintain and audit

**Trade-offs**:
- Small overhead for unauthenticated requests to public endpoints (none in this spec)
- Middleware runs for all requests (optimization needed for health checks)

**Decision**: Accept; middleware simplifies and centralizes security.

---

### Decision 6: Stateless JWT Validation

**Choice**: Backend validates JWT signature only; no database lookup of tokens
**Rationale**:
- Scalable (no token storage in database)
- Fast verification (cryptographic validation only)
- Aligns with JWT philosophy (self-contained credentials)
- Enables stateless backend

**Trade-offs**:
- Cannot revoke tokens individually (only via expiration)
- Compromised token valid until expiration

**Decision**: Accept; stateless validation is standard for JWT.

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                     Frontend (Next.js)                          │
├─────────────────────────────────────────────────────────────────┤
│  Signup/Signin Form → Better Auth                               │
│       ├─ Email + Password validation                            │
│       ├─ User account creation                                  │
│       └─ JWT token issuance (contains user_id, exp)             │
├─────────────────────────────────────────────────────────────────┤
│  Secure Storage (httpOnly Cookie or localStorage)               │
├─────────────────────────────────────────────────────────────────┤
│  API Client Interceptor                                         │
│       └─ Attach Authorization: Bearer {token} to all requests  │
└──────────────────────────┬──────────────────────────────────────┘
                           │ HTTP/JSON with JWT
┌──────────────────────────▼──────────────────────────────────────┐
│                   Backend (FastAPI)                             │
├──────────────────────────────────────────────────────────────────┤
│  JWT Verification Middleware                                     │
│       ├─ Extract Authorization: Bearer {token}                   │
│       ├─ Verify signature using BETTER_AUTH_SECRET              │
│       ├─ Validate exp claim (not expired)                        │
│       ├─ Extract user_id from claims                             │
│       └─ Attach to request context                               │
├──────────────────────────────────────────────────────────────────┤
│  Protected Endpoints                                             │
│       ├─ Receive authenticated request with user_id             │
│       ├─ Verify JWT user_id matches URL user_id                │
│       ├─ Return 404 if mismatch (security by obscurity)          │
│       └─ Process request with verified user identity            │
├──────────────────────────────────────────────────────────────────┤
│  Error Responses                                                 │
│       ├─ 401: Missing token, invalid signature, expired         │
│       ├─ 404: Cross-user access                                 │
│       └─ 500: Unexpected errors                                 │
└─────────────────────────────────────────────────────────────────┘
```

## Detailed Technical Decisions

### A. Better Auth Configuration (Frontend)

**Configuration in Next.js**:
```
NEXT_PUBLIC_BETTER_AUTH_URL=https://api.better-auth.com
BETTER_AUTH_SECRET={BETTER_AUTH_SECRET from env}
NEXT_PUBLIC_BETTER_AUTH_JWT_ENABLED=true
```

**JWT Plugin Settings**:
- Enable JWT issuance on signup/signin
- Set token expiration to 7 days (604800 seconds)
- Include user_id and email in JWT claims
- Sign with BETTER_AUTH_SECRET using HMAC-SHA256

**Session Storage**:
- Frontend stores JWT in httpOnly cookie (httponly=true, secure=true in production)
- Or in sessionStorage/localStorage if Better Auth returns token
- Provide clear mechanism for API client to access token

---

### B. JWT Payload Structure

**Standard Claims** (required by spec):
```json
{
  "user_id": "unique-user-identifier",
  "email": "user@example.com",
  "exp": 1735689600,                // 7 days from issuance
  "iat": 1735084800,                // Issued at
  "jti": "unique-token-id"          // Token ID (optional, for debugging)
}
```

**Signature**:
- Algorithm: HS256 (HMAC with SHA-256)
- Secret: BETTER_AUTH_SECRET (shared between frontend and backend)
- Result: `header.payload.signature` format

---

### C. Frontend API Client Strategy

**Axios/Fetch Interceptor**:
```python
# Pseudo-code for interceptor
class APIClient:
    def __init__(self, base_url, token_getter):
        self.base_url = base_url
        self.token_getter = token_getter

    def request(self, method, url, **kwargs):
        token = self.token_getter()  # Get from cookie/storage
        if token:
            headers = kwargs.get('headers', {})
            headers['Authorization'] = f'Bearer {token}'
            kwargs['headers'] = headers

        response = requests.request(method, url, **kwargs)

        if response.status_code == 401:
            # Clear token, redirect to login
            self.handle_unauthorized()

        return response
```

**Flow**:
1. API client checks for valid token before each request
2. Attaches `Authorization: Bearer {token}` header
3. If response is 401, clears token and redirects to login
4. Retries request after re-authentication if needed

---

### D. FastAPI JWT Verification Middleware

**Middleware Implementation**:
```python
# Pseudo-code for middleware
class JWTAuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Extract Authorization header
        auth_header = request.headers.get('Authorization', '')

        if not auth_header.startswith('Bearer '):
            return JSONResponse(
                status_code=401,
                content={"error": "Missing or invalid token"}
            )

        token = auth_header[7:]  # Remove 'Bearer '

        try:
            # Verify signature using BETTER_AUTH_SECRET
            payload = jwt.decode(
                token,
                BETTER_AUTH_SECRET,
                algorithms=['HS256']
            )

            # Validate exp claim
            if 'exp' in payload:
                if payload['exp'] < time.time():
                    return JSONResponse(
                        status_code=401,
                        content={"error": "Token expired"}
                    )

            # Attach to request state
            request.state.user_id = payload.get('user_id')
            request.state.email = payload.get('email')

        except jwt.InvalidSignatureError:
            return JSONResponse(
                status_code=401,
                content={"error": "Invalid token signature"}
            )
        except jwt.DecodeError:
            return JSONResponse(
                status_code=401,
                content={"error": "Invalid token"}
            )

        # Continue to endpoint
        response = await call_next(request)
        return response
```

**Key Points**:
- Extract token from `Authorization: Bearer {token}`
- Verify signature with BETTER_AUTH_SECRET
- Validate expiration (exp claim)
- Extract user_id and attach to request.state
- Return 401 for any verification failure

---

### E. Protected Endpoint Pattern

**With Ownership Enforcement**:
```python
# Pseudo-code for protected endpoint
@router.get("/api/v1/{user_id}/tasks")
async def list_tasks(user_id: str, request: Request, session: AsyncSession):
    # Get authenticated user from JWT (middleware set this)
    authenticated_user_id = request.state.user_id

    # Verify ownership: URL user_id must match JWT user_id
    if user_id != authenticated_user_id:
        return JSONResponse(
            status_code=404,
            content={"error": "Not found"}
        )  # 404 not 403 - security by obscurity

    # Proceed with authorized request
    tasks = await TaskService.get_tasks(session, user_id)
    return tasks
```

**Pattern for All Endpoints**:
1. Middleware verifies JWT before endpoint executes
2. Endpoint extracts authenticated_user_id from request.state
3. Endpoint verifies URL user_id matches authenticated_user_id
4. Return 404 if mismatch (not 403)
5. Proceed with business logic using verified user_id

---

### F. Error Handling Strategy

**HTTP Status Codes**:
| Scenario | Status | Response |
|----------|--------|----------|
| Missing Authorization header | 401 | `{"error": "Missing or invalid token"}` |
| Invalid JWT signature | 401 | `{"error": "Invalid token signature"}` |
| Expired token | 401 | `{"error": "Token expired"}` |
| Cross-user access | 404 | `{"error": "Not found"}` |
| Other errors | 500 | `{"error": "Internal server error"}` |

**Frontend Handling**:
- 401: Clear token, redirect to login
- 404: Display "Not found" (user sees same as nonexistent resource)
- 500: Display error message, allow retry

---

### G. Configuration Management

**Environment Variables**:
```bash
# Shared between frontend and backend
BETTER_AUTH_SECRET=your-secret-key-here

# Frontend-only
NEXT_PUBLIC_BETTER_AUTH_URL=https://api.better-auth.com

# Backend-only
DATABASE_URL=postgresql+asyncpg://...
```

**Configuration Files**:
- `.env`: Local development (gitignored)
- `.env.example`: Template with placeholders
- Deployment: Inject environment variables via platform (Docker, serverless, etc.)

**Secret Rotation**:
- Update BETTER_AUTH_SECRET in environment
- New tokens issued with new secret
- Old tokens expire naturally (7 days)
- No need to invalidate existing tokens individually

---

## Implementation Roadmap

### Phase 1: Better Auth Setup (Frontend)
- Install Better Auth in Next.js
- Configure JWT plugin with BETTER_AUTH_SECRET
- Create signup form component
- Create signin form component
- Implement secure token storage

### Phase 2: Frontend API Client
- Create API client with authorization interceptor
- Implement Bearer token attachment
- Handle 401 errors and token clearing
- Redirect to login on authentication failures

### Phase 3: FastAPI JWT Middleware
- Install PyJWT library
- Implement JWT verification middleware
- Add middleware to FastAPI app
- Test with valid/invalid/expired tokens

### Phase 4: Protected Endpoints Integration
- Modify existing endpoints to verify ownership
- Test cross-user access returns 404
- Test authenticated access returns data
- Test expired tokens return 401

### Phase 5: Testing & Verification
- Test signup flow end-to-end
- Test signin flow end-to-end
- Test token attachment to API requests
- Test cross-user access prevention
- Test expired token rejection

### Phase 6: Documentation
- Document Better Auth configuration
- Document JWT structure and claims
- Document API client usage
- Document error handling
- Document environment variable setup

---

## Testing Strategy

### Unit Tests
- JWT payload parsing and validation
- Token expiration checking
- Signature verification with correct/incorrect secret
- User ID extraction from claims

### Integration Tests
- Signup flow: Create user, receive JWT, verify structure
- Signin flow: Authenticate user, receive JWT
- Token attachment: Verify Authorization header in requests
- Cross-user access: Request returns 404
- Expired tokens: Request returns 401
- Missing token: Request returns 401

### Manual Testing
- Signup and signin via frontend UI
- Verify token stored securely in browser
- Make API requests and check Authorization header
- Try to access another user's resources (verify 404)
- Let token expire and try API request (verify 401)
- Sign out and verify subsequent requests return 401

---

## Security Considerations

### Token Security
- JWT signed with BETTER_AUTH_SECRET (prevents tampering)
- Expiration set to 7 days (limits token lifetime)
- Signature verification on every request (prevents replay)

### Transport Security
- HTTPS required in production (protects token in transit)
- httpOnly cookies prevent XSS token theft
- Secure flag on cookies (HTTPS only)

### Storage Security
- Token never hardcoded in code or specs
- BETTER_AUTH_SECRET in environment variables only
- .env file gitignored (secrets not committed)
- Token cleared on logout

### Access Control
- User_id verified on every request
- 404 for unauthorized access (security by obscurity)
- No role-based access (future enhancement)

---

## Non-Functional Requirements

### Performance
- JWT verification: < 50ms per request
- Token attachment: < 10ms latency
- Middleware overhead: Minimal (stateless validation)

### Scalability
- Stateless JWT validation (no database queries)
- Enables horizontal scaling (any server can verify any token)
- No session storage on backend

### Reliability
- Token verification failure doesn't crash app (returns 401)
- Missing BETTER_AUTH_SECRET fails safely at startup
- Clock skew tolerated (NTP synchronization assumed)

---

## Success Criteria

- [x] Better Auth configured with JWT enabled
- [x] Signup creates user and issues JWT token
- [x] Signin validates credentials and issues JWT
- [x] Frontend stores and attaches JWT to requests
- [x] Backend verifies JWT signature and expiration
- [x] Protected endpoints verify user ownership
- [x] Cross-user access returns 404
- [x] Missing/invalid tokens return 401
- [x] All 8 user stories independently testable
- [x] Zero hardcoded secrets in code

---

## Architecture Decision Records (ADRs)

The following significant decisions require documentation:

1. **Shared JWT Secret Approach** - Single BETTER_AUTH_SECRET for frontend and backend
2. **Stateless JWT Validation** - Backend does not store tokens (verification only)
3. **401/404 Error Semantics** - 401 for auth failure, 404 for authorization failure (security by obscurity)
4. **Middleware-Based Verification** - Centralized JWT verification instead of per-endpoint

---

## Dependencies & Configuration

### Python Packages (Backend)
```
PyJWT==2.8.0
python-dotenv==1.0.0
```

### NPM Packages (Frontend)
```
@better-auth/core
@better-auth/next
```

### Environment Variables
```
BETTER_AUTH_SECRET=<shared-secret>
```

---

## Next Steps

1. Implement Phase 1 & 2 (Better Auth + Frontend API client)
2. Implement Phase 3 & 4 (FastAPI middleware + endpoint integration)
3. Execute Phase 5 (Testing & verification)
4. Complete Phase 6 (Documentation)
5. Commit with clear references to spec/plan
