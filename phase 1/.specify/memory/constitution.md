# Project Constitution
Project Title: The Evolution of Todo
Phase: I — In-Memory Python Console Application

────────────────────────────────────────
1. PURPOSE & VISION
────────────────────────────────────────
This project demonstrates the real-world evolution of software systems
using Spec-Driven Development and AI agents.

Students act as Product Architects.
AI agents perform planning, design, and implementation.
Manual coding by humans is strictly prohibited.
The focus is not feature richness, but process correctness,
auditability, and architectural clarity.

────────────────────────────────────────
2. DEVELOPMENT METHODOLOGY
────────────────────────────────────────
This project MUST follow the Spec-Kit Plus workflow exactly:

1. Specification (what to build)
2. Plan (how to build it)
3. Task Breakdown (atomic steps)
4. Implementation (via AI agent)
5. Validation against the specification

No step may be skipped, merged, or reordered.
All artifacts must be preserved in `specs_history/`.

────────────────────────────────────────
3. AI AGENT USAGE
────────────────────────────────────────
Claude Code:
- Primary implementation agent
- Generates all Python source code
- Must follow specifications verbatim

Qwen:
- Reasoning and validation agent
- Reviews logic, edge cases, and design clarity
- Flags inconsistencies or spec violations

In all cases, the written specification is the source of truth.

────────────────────────────────────────
4. PROJECT SCOPE — PHASE I ONLY
────────────────────────────────────────
The system shall be a command-line Todo application written in Python 3.13+.
Data Handling Rules:
- All data is stored in memory only
- No file system usage
- No databases
- Data resets on program termination

Mandatory Core Features:
- Add Task (title and description)
- View Task List with unique IDs and status
- Update Task details
- Delete Task by ID
- Mark Task as complete or incomplete

────────────────────────────────────────
5. CONSTRAINTS (STRICT)
────────────────────────────────────────
The following are not allowed:

- Manual coding by the human
- Additional features beyond the specification
- External frameworks or libraries
- Persistent storage of any kind
- Assumptions not explicitly written in the spec

If a requirement is unclear, the AI must ask for clarification.
Guessing is forbidden.

────────────────────────────────────────
6. ARCHITECTURAL PRINCIPLES
────────────────────────────────────────
The codebase must:
- Follow clean code principles
- Use clear separation of concerns
- Be simple, readable, and beginner-friendly
- Avoid over-engineering
- Use a proper Python project structure

────────────────────────────────────────
7. QUALITY STANDARDS
────────────────────────────────────────
All outputs must:

- Fully satisfy the approved specification
- Provide a clear and intuitive CLI experience
- Use meaningful naming conventions
- Prefer simplicity over complexity

────────────────────────────────────────
8. REQUIRED REPOSITORY STRUCTURE
────────────────────────────────────────
The repository must contain:

/src            → Python source code
/specs_history  → All specs, plans, and task files
README.md       → Setup and usage instructions
constitution.md → This document

────────────────────────────────────────
9. FINAL RULE
────────────────────────────────────────
If a feature, behavior, or decision is not explicitly
defined in the specification, it does not exist.
