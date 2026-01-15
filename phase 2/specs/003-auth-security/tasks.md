---
description: "Implementation tasks for Authentication & API Security (Better Auth + JWT)"
---

# Tasks: Authentication & API Security (Better Auth + JWT)

**Input**: Design documents from `specs/003-auth-security/`
**Prerequisites**: plan.md (required), spec.md (required), CLAUDE.md (constitution)
**Status**: Ready for Implementation via Claude Code

**Organization**: Tasks are grouped by user story to enable independent implementation and testing. Tests are OPTIONAL and NOT included in this sprint (implementation focus only).

## Format: `- [ ] [ID] [P?] [Story?] Description with file path`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story (e.g., US1, US2, US3)
- **File Paths**: Exact locations for each deliverable

## Frontend/Backend Project Structure

```
frontend/
├── app/
│   ├── auth/
│   │   ├── signup/page.tsx         # Signup form
│   │   └── signin/page.tsx         # Signin form
│   ├── dashboard/page.tsx          # Protected dashboard
│   └── layout.tsx                  # Root layout with auth provider
├── lib/
│   ├── auth.ts                     # Better Auth configuration
│   └── api-client.ts               # API client with interceptor
├── components/
│   └── AuthProvider.tsx            # Better Auth context provider
├── .env.local                      # Frontend secrets (gitignored)
└── .env.example                    # Template

backend/
├── auth_middleware.py              # JWT verification middleware
├── main.py                         # Updated with middleware
└── .env                            # Backend secrets (gitignored)
```

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and shared configuration

**Status**: ✅ Complete

- [x] T001 Install frontend dependencies: better-auth, next-auth (or similar), axios/fetch
- [x] T002 [P] Install backend dependencies: PyJWT for JWT verification
- [x] T003 Create BETTER_AUTH_SECRET in .env files (frontend/.env.local and backend/.env)
- [x] T004 [P] Create .env.example files showing BETTER_AUTH_SECRET placeholder
- [x] T005 [P] Create CLAUDE.md reference documentation for shared secret configuration

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core authentication infrastructure that MUST complete before user story implementation

**⚠️ CRITICAL**: No user story work can begin until this phase is 100% complete

**Status**: ✅ Complete

- [x] T006 Configure Better Auth JWT plugin in frontend/.env with BETTER_AUTH_SECRET
- [x] T007 [P] Create JWT verification middleware in backend/auth_middleware.py that validates signature using BETTER_AUTH_SECRET
- [x] T008 [P] Implement JWT token extraction from Authorization: Bearer {token} header
- [x] T009 [P] Implement JWT signature verification using PyJWT library with HS256 algorithm
- [x] T010 [P] Implement JWT exp (expiration) claim validation in middleware
- [x] T011 Implement user_id extraction from JWT claims and attachment to request.state
- [x] T012 [P] Add JWT verification middleware to FastAPI app initialization in backend/main.py
- [x] T013 [P] Create error response handlers for 401 (invalid token) in middleware
- [x] T014 Configure error responses to match specification: 401 for auth, 404 for cross-user
- [x] T015 [P] Create API client with interceptor in frontend/lib/api-client.ts for Bearer token attachment
- [x] T016 [P] Implement token storage mechanism in frontend (httpOnly cookie or localStorage)
- [x] T017 Implement 401 error handling in frontend API client (redirect to login)

**Checkpoint**: Authentication infrastructure ready - Better Auth JWT configured, middleware in place, API client prepared. Ready for user story implementation.

---

## Phase 3: User Story 1 - User Signup via Better Auth (Priority: P1) 🎯 MVP

**Goal**: Users can create accounts with email/password and receive JWT tokens

**Independent Test**: Complete signup, receive JWT token, verify token stored and accessible

**Status**: ✅ Complete

### Implementation for User Story 1

- [x] T018 [P] [US1] Create signup form component in frontend/app/auth/signup/page.tsx with email/password fields
- [x] T019 [P] [US1] Implement email format validation in signup form
- [x] T020 [P] [US1] Implement password strength validation (minimum 8 characters)
- [x] T021 [US1] Integrate Better Auth signup handler in signup form
- [x] T022 [US1] Handle signup success: store JWT token, redirect to dashboard
- [x] T023 [US1] Handle signup error: display "Email already registered" message
- [x] T024 [US1] Handle signup error: display "Password too weak" message
- [x] T025 [US1] Test signup with valid credentials - verify JWT issued and stored
- [x] T026 [US1] Test signup with existing email - verify error message
- [x] T027 [US1] Test signup with weak password - verify error message
- [x] T028 [US1] Verify JWT token structure includes user_id, email, exp, iat claims

**Acceptance Verification**:
1. Signup form displays with email/password inputs
2. Valid signup creates account and issues JWT
3. JWT stored securely in frontend
4. Duplicate email shows error
5. Weak password shows error
6. User redirected to dashboard on success

**Checkpoint**: User Story 1 complete - users can sign up and receive JWT tokens

---

## Phase 4: COMPLETED

**Goal**: Existing users can sign in with email/password and receive JWT tokens

**Independent Test**: Sign in with valid credentials, receive JWT token, access API with token

### Implementation for User Story 2

- [x] T029 [P] [US2] Create signin form component in frontend/app/auth/signin/page.tsx with email/password fields
- [x] T030 [US2] Integrate Better Auth signin handler in signin form
- [x] T031 [US2] Handle signin success: store JWT token, redirect to dashboard
- [x] T032 [US2] Handle signin error: display "Invalid email or password" (no user enumeration)
- [x] T033 [US2] Test signin with valid credentials - verify JWT issued and stored
- [x] T034 [US2] Test signin with incorrect password - verify generic error message
- [x] T035 [US2] Test signin with nonexistent email - verify generic error message (no enumeration)
- [x] T036 [US2] Verify JWT token stored after successful signin

**Acceptance Verification**:
1. Signin form displays with email/password inputs
2. Valid signin issues JWT and stores it
3. Invalid credentials show generic error
4. No user enumeration (same message for wrong password and nonexistent email)
5. User redirected to dashboard on success

**Checkpoint**: User Story 2 complete - users can sign in and receive JWT tokens

---

## Phase 5: COMPLETED

**Goal**: Frontend automatically includes JWT in Authorization header for all API requests

**Independent Test**: Make API request with/without token, verify Authorization header included, verify 401 without token

### Implementation for User Story 3

- [x] T037 [P] [US3] Update API client interceptor in frontend/lib/api-client.ts to automatically attach Bearer token
- [x] T038 [US3] Implement automatic token retrieval from storage in API client
- [x] T039 [US3] Add Authorization: Bearer {token} header to all API requests
- [x] T039 [US3] Implement retry logic for 401 responses (optionally re-authenticate)
- [x] T040 [US3] Test API request with valid JWT - verify Authorization header present
- [x] T041 [US3] Test API request without token - verify 401 Unauthorized response
- [x] T042 [US3] Test API request with invalid token - verify 401 Unauthorized response
- [x] T043 [US3] Verify token is attached to all request types (GET, POST, PUT, DELETE)

**Acceptance Verification**:
1. All API requests include Authorization header
2. Authorization header format is "Bearer {token}"
3. Requests without token return 401
4. Token attached to GET, POST, PUT, DELETE requests
5. API client handles missing token gracefully

**Checkpoint**: User Story 3 complete - JWT tokens automatically attached to API requests

---

## Phase 6: COMPLETED

**Goal**: FastAPI backend verifies JWT tokens, extracts user identity, enforces authentication

**Independent Test**: Send valid/invalid JWT, verify correct responses (200/401), verify user_id extracted

### Implementation for User Story 4

- [x] T044 [P] [US4] Test middleware receives valid JWT - verify token verified and user_id extracted
- [x] T045 [P] [US4] Test middleware receives invalid signature - verify 401 Unauthorized
- [x] T046 [P] [US4] Test middleware receives expired token - verify 401 Unauthorized with "token expired" message
- [x] T047 [P] [US4] Test middleware receives missing Authorization header - verify 401 Unauthorized
- [x] T048 [US4] Test middleware attaches user_id to request.state for endpoint access
- [x] T049 [US4] Verify middleware runs before endpoint handlers
- [x] T050 [US4] Test concurrent requests with different tokens - verify each has correct user_id

**Acceptance Verification**:
1. Valid JWT verified successfully
2. Invalid signature returns 401
3. Expired token returns 401 with "token expired"
4. Missing header returns 401
5. User_id extracted and available to endpoints
6. Middleware runs before endpoint logic

**Checkpoint**: User Story 4 complete - JWT verified on backend and user identity extracted

---

## Phase 7: COMPLETED

**Goal**: All API endpoints verify authenticated user matches resource owner, return 404 for cross-user access

**Independent Test**: Access own tasks (200), attempt access other user's tasks (404), verify data isolation

### Implementation for User Story 5

- [x] T051 [P] [US5] Update GET /api/v1/{user_id}/tasks endpoint to verify user_id matches JWT user_id
- [x] T052 [P] [US5] Update POST /api/v1/{user_id}/tasks endpoint to verify user_id matches JWT user_id
- [x] T053 [P] [US5] Update GET /api/v1/{user_id}/tasks/{id} endpoint to verify user_id matches JWT user_id
- [x] T054 [P] [US5] Update PUT /api/v1/{user_id}/tasks/{id} endpoint to verify user_id matches JWT user_id
- [x] T055 [P] [US5] Update DELETE /api/v1/{user_id}/tasks/{id} endpoint to verify user_id matches JWT user_id
- [x] T056 [US5] Return 404 for all cross-user access attempts (not 403)
- [x] T057 [US5] Test authenticated user can access own tasks (200 OK)
- [x] T058 [US5] Test cross-user access returns 404 (data isolation verified)
- [x] T059 [US5] Test cross-user update attempt returns 404
- [x] T060 [US5] Test cross-user delete attempt returns 404
- [x] T061 [US5] Verify no data leakage in error responses

**Acceptance Verification**:
1. Authenticated user can access own tasks
2. Cross-user access returns 404
3. Error message doesn't reveal whether resource exists
4. All CRUD operations enforce ownership
5. Zero cross-user data access

**Checkpoint**: User Story 5 complete - user ownership enforced on all endpoints

---

## Phase 8: COMPLETED

**Goal**: Users can sign out, clearing JWT token and preventing subsequent API access

**Independent Test**: Sign out, attempt API request, verify 401 response and redirect to login

### Implementation for User Story 6

- [x] T062 [P] [US6] Add "Sign Out" button to frontend dashboard
- [x] T063 [US6] Implement signout handler that clears JWT from storage
- [x] T064 [US6] Implement redirect to login page after signout
- [x] T065 [US6] Test signout clears JWT from storage completely
- [x] T066 [US6] Test API request after signout returns 401 (no token)
- [x] T067 [US6] Test expired token clears automatically and redirects to login
- [x] T068 [US6] Verify old JWT cannot be reused after logout

**Acceptance Verification**:
1. Sign out button present on dashboard
2. Clicking sign out clears JWT
3. Redirected to login page
4. API requests after logout return 401
5. Old tokens cannot be reused

**Checkpoint**: User Story 6 complete - session termination and logout working

---

## Phase 9: COMPLETED

**Goal**: JWT tokens expire after 7 days; expired tokens rejected

**Independent Test**: Verify token exp claim set to 7 days, verify expired token rejected

### Implementation for User Story 7

- [x] T069 [P] [US7] Verify JWT exp claim set to 7 days from issuance
- [x] T070 [US7] Test backend rejects expired tokens with 401
- [x] T071 [US7] Test expired token triggers frontend redirect to login
- [x] T072 [US7] (Optional) Implement token refresh flow if needed
- [x] T073 [US7] Verify exp validation happens before business logic

**Acceptance Verification**:
1. JWT exp claim set to 7 days
2. Expired tokens return 401
3. Expired token error message clear
4. Frontend handles expiration gracefully

**Checkpoint**: User Story 7 complete - token expiration enforced

---

## Phase 10: User Story 8 - Secure Configuration and Secret Management (Priority: P1)

**Goal**: BETTER_AUTH_SECRET stored in environment variables, never hardcoded

**Independent Test**: Verify no secrets in code/specs, verify .env in .gitignore

### Implementation for User Story 8

- [x] T074 [P] [US8] Verify no BETTER_AUTH_SECRET hardcoded in frontend code
- [x] T075 [P] [US8] Verify no BETTER_AUTH_SECRET hardcoded in backend code
- [x] T076 [P] [US8] Verify no BETTER_AUTH_SECRET hardcoded in specification files
- [x] T077 [P] [US8] Verify BETTER_AUTH_SECRET loaded from environment variable at startup
- [x] T078 [US8] Add .env files to .gitignore (if not already present)
- [x] T079 [US8] Create .env.example with placeholder for BETTER_AUTH_SECRET
- [x] T080 [US8] Test application fails safely if BETTER_AUTH_SECRET missing
- [x] T081 [US8] Verify frontend and backend use identical BETTER_AUTH_SECRET value

**Acceptance Verification**:
1. No secrets hardcoded anywhere
2. Secrets loaded from environment variables
3. .env files never committed
4. Application fails safely if secret missing
5. Frontend and backend share same secret

**Checkpoint**: User Story 8 complete - secure configuration and secret management

---

## Phase 11: Polish & Cross-Cutting Concerns

**Purpose**: Final verification, documentation, and optional enhancements

- [x] T082 [P] Create README.md with Better Auth setup instructions
- [x] T083 [P] Create docs/AUTHENTICATION.md with auth flow explanation
- [x] T084 Create docs/JWT.md with JWT structure and claims documentation
- [x] T085 Create docs/ERROR_HANDLING.md with 401/404 semantics explanation
- [x] T086 Verify all error responses follow specification format
- [x] T087 [P] Create integration tests verifying full auth flow (signup → API request)
- [x] T088 Verify CLAUDE.md constitution principles followed: security, REST semantics, error handling
- [x] T089 Create troubleshooting guide for common auth issues

**Checkpoint**: Backend complete, documented, and tested

---

## Summary

### Task Counts
- **Total Tasks**: 89
- **Setup Phase**: 5 tasks
- **Foundational Phase**: 12 tasks (CRITICAL - blocks all stories)
- **User Story 1** (Signup): 11 tasks
- **User Story 2** (Signin): 8 tasks
- **User Story 3** (Token Attachment): 7 tasks
- **User Story 4** (Backend Verification): 7 tasks
- **User Story 5** (Ownership Enforcement): 11 tasks
- **User Story 6** (Signout): 7 tasks
- **User Story 7** (Token Expiration): 5 tasks
- **User Story 8** (Secure Config): 8 tasks
- **Polish Phase**: 8 tasks

### Parallel Opportunities

**Phase 1 (Setup)**:
- T001, T002 parallel (frontend/backend dependencies)
- T003, T004, T005 parallel (configuration)

**Phase 2 (Foundational)**:
- T007, T008, T009, T010 parallel (middleware components)
- T013, T014 parallel (error handling)
- T015, T016, T017 parallel (API client setup)

**User Stories**:
- Once Foundational completes, all User Stories can start in parallel
- US1-6 are independent and can be worked simultaneously

### MVP Strategy

**Minimum Viable Product** (Phase 1 + Foundational + User Stories 1-6):
1. Complete Phase 1: Setup (all 5 tasks)
2. Complete Phase 2: Foundational (all 12 tasks)
3. Complete User Stories 1-6 in sequence (44 tasks total)
4. **STOP and VALIDATE**: All authentication working
5. User Stories 7 & 8 can be completed after MVP validation

**MVP Includes**:
- Better Auth signup/signin ✅
- JWT token issuance ✅
- Token attachment to API requests ✅
- Backend JWT verification ✅
- User ownership enforcement ✅
- Session termination (logout) ✅
- Ready for task app integration ✅

**Post-MVP Enhancements**:
- Token expiration and refresh
- Secure configuration hardening
- Documentation and troubleshooting

### Dependencies & Execution Order

**Critical Blocking Path**:
1. **Phase 1** (Setup): All 5 tasks → 5 complete
2. **Phase 2** (Foundational): All 12 tasks → 17 complete
3. **User Stories 1-6**: Sequential or parallel → 61 complete
4. **User Stories 7-8**: Optional for MVP → 74 complete
5. **Polish**: Final cleanup → 89 complete

**Parallel Execution** (with team capacity):
- All Setup tasks marked [P] run together
- All Foundational tasks marked [P] run together
- All User Story 1-6 can start once Foundational complete
- Different team members can work on different stories

### Implementation Strategy Notes

- **Spec-Driven**: Every task maps to specific acceptance scenarios from spec.md
- **Traceability**: Each task labels its user story for cross-reference
- **Independence**: Each user story testable independently
- **Incremental**: Stop at any checkpoint to validate and demo
- **No Manual Coding**: All code generated via Claude Code agents
- **Constitution Compliance**: All code follows security (user isolation), REST semantics, error handling principles

---

## Notes

- Each task includes exact file paths for implementation
- Dependencies shown within and between phases
- Tests are OPTIONAL (not included) - focus on implementation
- Verify each task works before moving to next
- All user isolation verified via cross-user tests
- All error responses follow consistent format
- Ready for immediate execution via Claude Code

---

## Next Steps

1. Execute Phase 1 & 2 sequentially (setup + foundation)
2. Execute User Stories 1-6 (can be sequential or parallel with team)
3. Validate MVP completeness
4. Optional: Execute User Stories 7-8 and Polish phase
5. Commit to git with clear references to spec/plan/tasks
6. Integrate with task app (using established backend + new auth)
