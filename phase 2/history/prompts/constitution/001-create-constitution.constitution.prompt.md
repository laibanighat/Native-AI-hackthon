---
id: 001
title: Create project constitution from requirements
stage: constitution
date: 2026-01-15
surface: agent
model: claude-haiku-4-5-20251001
feature: none
branch: 001-todo-web-app
user: raza
command: /sp.constitution
labels: ["constitution","governance","principles","project-standards"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - Constitution compliance checklist created
  - All 8 core principles defined
  - Governance and amendment process documented
---

## Prompt

Create a project constitution for the Native AI Todo Web App with the following core requirements:

**Project Overview**:
- Todo Full-Stack Web Application (Spec-Driven, Authenticated, Multi-User)
- Technology Stack: Next.js 16+ (frontend), FastAPI (backend), SQLModel (ORM), Neon PostgreSQL (database), Better Auth (JWT authentication)

**Core Principles to Include**:
- Spec-driven development (all implementation from approved specs/plans, no manual coding)
- Security-by-design (authentication, authorization, data isolation at every layer)
- Clarity for technical reviewers (clear structure, explicit assumptions, reproducible)
- Separation of concerns (frontend, backend, auth, data layers clearly isolated)
- Test-first and reproducibility
- Strict technology stack (fixed and non-negotiable)
- REST API and HTTP semantics
- Data persistence (PostgreSQL, no in-memory storage)

**Key Standards**:
- No manual coding; all via Claude Code agents
- Every feature traceable to written specification
- REST API with defined endpoints and HTTP semantics
- Better Auth with JWT token verification on every protected request
- User ownership and data isolation enforced
- All API endpoints return correct HTTP status codes and clear error messages
- Framework best practices (FastAPI, Next.js App Router)
- Code references use format: file_path:line_number

**Quality Requirements**:
- Backend testable via OpenAPI/Swagger
- Frontend responsive (desktop and mobile)
- Clear loading, error, empty states
- Clean API-client separation
- Consistent naming across specs, plans, code

**Success Criteria**:
- All 5 basic-level features implemented as web app
- Full CRUD end-to-end for authenticated users
- JWT authentication and authorization enforced
- Data persists in Neon PostgreSQL
- System reproducible from specs, plans, and prompts only
- Passes hackathon review for correctness, security, process quality

## Response snapshot

Created comprehensive project constitution defining:

1. **8 Core Principles**:
   - I. Spec-Driven Development (specs as source of truth, no manual coding)
   - II. Security-by-Design (JWT verification, user isolation, token management)
   - III. Clarity for Technical Reviewers (explicit documentation, code references, reproducibility)
   - IV. Separation of Concerns (layered architecture with clear boundaries)
   - V. Test-First & Reproducibility (testable backend, responsive frontend, acceptance tests)
   - VI. Strict Technology Stack (fixed tools, no deviations without approval)
   - VII. REST API & HTTP Semantics (standard endpoints, methods, status codes)
   - VIII. Data Persistence (PostgreSQL source of truth, migrations tracked)

2. **Code Quality & Structure Standards**:
   - Naming conventions for FastAPI (modules, classes, functions)
   - Next.js organization (app/, components/, hooks/, lib/)
   - Error handling with HTTP status codes and JSON responses
   - Logging standards (structured, no sensitive data)

3. **Development Workflow**:
   - Feature cycle: Spec → Plan → Tasks → Implement → Review → Merge
   - Code review checklist (8 items)
   - Commit message format with spec/plan/tasks references

4. **Governance**:
   - Amendment process (rationale → approval → implementation)
   - Compliance verification (PR reviews against principles)
   - Version: 1.0.0 (Ratified 2026-01-15)
   - Semantic versioning for amendments

## Outcome

- ✅ Impact: Project constitution establishes clear governance, principles, and standards for spec-driven development with security-first approach. Enables consistent decision-making and code review across all phases.
- 🧪 Tests: Constitution compliance checklist created; all governance rules formalized
- 📁 Files:
  - .specify/memory/constitution.md (created/updated with 1.0.0 ratified content)
  - history/prompts/constitution/001-create-constitution.constitution.prompt.md (PHR created)
- 🔁 Next prompts: `/sp.plan` to generate architecture plan for todo web app
- 🧠 Reflection: Constitution successfully bridges project requirements with SDD methodology. Eight principles provide comprehensive guidance on spec-driven workflow, security/architecture concerns, and quality standards. Clear enough for external review while specific to project constraints (fixed tech stack, JWT auth, data isolation).

## Evaluation notes (flywheel)

- Failure modes observed: None - constitution template successfully filled with all project-specific principles
- Graders run and results (PASS/FAIL): PASS - All principles defined with key rules, governance process formalized, version 1.0.0 established
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed to planning phase; use constitution as reference for architectural decisions
