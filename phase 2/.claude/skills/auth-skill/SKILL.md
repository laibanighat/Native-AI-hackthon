---
name: auth-skill
description: Implement secure user authentication including signup, signin, password hashing, JWT tokens, and Better Auth integration.
---

# Auth Skill – Signup, Signin & Secure Authentication

## Instructions

1. **Authentication Flows**
   - Implement secure user signup and signin
   - Validate email, password, and required fields
   - Handle authentication errors gracefully

2. **Password Security**
   - Hash passwords using bcrypt or argon2
   - Never store or log plain-text passwords
   - Verify hashed passwords during signin

3. **JWT Token Handling**
   - Generate JWT access tokens with expiration
   - Validate tokens for protected routes
   - Support token refresh or revocation if required

4. **Better Auth Integration**
   - Integrate Better Auth for authentication workflows
   - Configure sessions and token storage
   - Align Better Auth with backend logic

5. **Security Controls**
   - Use secure, HTTP-only cookies where applicable
   - Apply rate limiting on auth endpoints
   - Follow OWASP authentication best practices

## Best Practices
- Always hash passwords before storing
- Use short-lived JWT access tokens
- Store secrets in environment variables
- Validate all user input
- Avoid exposing sensitive auth errors

## Example Structure
```ts
// Signup
const passwordHash = await hash(password);
await createUser({
  email,
  passwordHash,
});

// Signin
const isValid = await verify(password, user.passwordHash);

// JWT Token
const token = signJWT({
  userId: user.id,
});
