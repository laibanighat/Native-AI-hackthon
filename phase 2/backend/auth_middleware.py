"""
JWT Authentication Middleware for FastAPI

This middleware verifies JWT tokens issued by Better Auth and attaches authenticated user context to requests.

Key responsibilities:
- Extract JWT from Authorization: Bearer {token} header
- Verify token signature using BETTER_AUTH_SECRET with HS256 algorithm
- Validate token expiration
- Extract user_id and email from JWT claims
- Attach authenticated user context to request.state for endpoint access
- Return 401 Unauthorized for missing/invalid/expired tokens
"""

import jwt
import time
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.status import HTTP_401_UNAUTHORIZED
from config import settings


class JWTAuthMiddleware(BaseHTTPMiddleware):
    """
    FastAPI middleware for JWT token verification.

    Applies to all requests and performs stateless JWT validation:
    - Extracts token from Authorization header
    - Verifies signature and expiration
    - Attaches user_id to request.state for protected endpoints
    """

    async def dispatch(self, request: Request, call_next):
        """
        Process request through JWT verification pipeline.

        Args:
            request: FastAPI Request object
            call_next: Callable to proceed to next middleware/endpoint

        Returns:
            Response with authenticated context, or 401 if verification fails
        """

        # Get Authorization header
        auth_header = request.headers.get("Authorization", "")

        # Check for Bearer token format
        if not auth_header.startswith("Bearer "):
            return JSONResponse(
                status_code=HTTP_401_UNAUTHORIZED,
                content={"error": "Missing or invalid token", "detail": "Authorization header must be 'Bearer <token>'"},
            )

        # Extract token from "Bearer <token>"
        token = auth_header[7:]

        try:
            # Verify JWT signature using BETTER_AUTH_SECRET
            # Algorithm: HS256 (HMAC with SHA-256)
            payload = jwt.decode(
                token,
                settings.BETTER_AUTH_SECRET,
                algorithms=["HS256"]
            )

            # Validate exp (expiration) claim
            if "exp" in payload:
                if payload["exp"] < time.time():
                    return JSONResponse(
                        status_code=HTTP_401_UNAUTHORIZED,
                        content={"error": "Token expired", "detail": "Your session has expired. Please sign in again."},
                    )

            # Extract user_id and email from claims
            user_id = payload.get("user_id")
            email = payload.get("email")

            if not user_id:
                return JSONResponse(
                    status_code=HTTP_401_UNAUTHORIZED,
                    content={"error": "Invalid token", "detail": "Token missing required user_id claim"},
                )

            # Attach authenticated user context to request
            request.state.user_id = user_id
            request.state.email = email
            request.state.authenticated = True

        except jwt.InvalidSignatureError:
            return JSONResponse(
                status_code=HTTP_401_UNAUTHORIZED,
                content={"error": "Invalid token signature", "detail": "Token has been tampered with or uses wrong secret"},
            )
        except jwt.ExpiredSignatureError:
            return JSONResponse(
                status_code=HTTP_401_UNAUTHORIZED,
                content={"error": "Token expired", "detail": "Your session has expired. Please sign in again."},
            )
        except jwt.DecodeError:
            return JSONResponse(
                status_code=HTTP_401_UNAUTHORIZED,
                content={"error": "Invalid token", "detail": "Could not decode token"},
            )
        except Exception as e:
            return JSONResponse(
                status_code=HTTP_401_UNAUTHORIZED,
                content={"error": "Authentication failed", "detail": str(e)},
            )

        # Continue to next middleware/endpoint
        response = await call_next(request)
        return response
