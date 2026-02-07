/**
 * Signin Page
 * User Story US2: Existing users can sign in with email/password
 */

"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import { signin } from "@/lib/auth";
import { storeToken } from "@/lib/api-client";
import styles from "../auth.module.css";

interface FormErrors {
  email?: string;
  password?: string;
  form?: string;
}

export default function SigninPage() {
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [errors, setErrors] = useState<FormErrors>({});

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setErrors({});

    // Client-side validation
    const newErrors: FormErrors = {};

    if (!email.trim()) {
      newErrors.email = "Email is required";
    }

    if (!password) {
      newErrors.password = "Password is required";
    }

    if (Object.keys(newErrors).length > 0) {
      setErrors(newErrors);
      return;
    }

    setIsLoading(true);

    try {
      const response = await signin({
        email: email.toLowerCase(),
        password,
      });

      if (response.error) {
        // Generic error message to prevent user enumeration
        setErrors({ form: "Invalid email or password" });
      } else {
        // Store JWT token
        storeToken(response.token);
        // Redirect to dashboard
        router.push("/dashboard");
      }
    } catch (error) {
      setErrors({ form: "Invalid email or password" });
      console.error("Signin error:", error);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className={styles.authContainer}>
      <div className={styles.authCard}>
        <div className={styles.authHeader}>
          <h1>Welcome Back</h1>
          <p>Sign in to access your tasks</p>
        </div>

        {errors.form && (
          <div className="alert alert-error">
            <span>{errors.form}</span>
          </div>
        )}

        <form onSubmit={handleSubmit} className={styles.authForm}>
          <div className="form-group">
            <label htmlFor="email">Email Address</label>
            <input
              id="email"
              type="email"
              placeholder="you@example.com"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              disabled={isLoading}
              aria-invalid={!!errors.email}
              aria-describedby={errors.email ? "email-error" : undefined}
            />
            {errors.email && (
              <small id="email-error" className="text-error">
                {errors.email}
              </small>
            )}
          </div>

          <div className="form-group">
            <label htmlFor="password">Password</label>
            <input
              id="password"
              type="password"
              placeholder="Enter your password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              disabled={isLoading}
              aria-invalid={!!errors.password}
              aria-describedby={errors.password ? "password-error" : undefined}
            />
            {errors.password && (
              <small id="password-error" className="text-error">
                {errors.password}
              </small>
            )}
          </div>

          <button
            type="submit"
            className="btn btn-primary btn-block"
            disabled={isLoading}
          >
            {isLoading ? (
              <>
                <span className="loading"></span>
                Signing in...
              </>
            ) : (
              "Sign In"
            )}
          </button>
        </form>

        <div className={styles.authFooter}>
          <p>
            Don't have an account?{" "}
            <Link href="/auth/signup" className={styles.authLink}>
              Create one here
            </Link>
          </p>
        </div>
      </div>
    </div>
  );
}
