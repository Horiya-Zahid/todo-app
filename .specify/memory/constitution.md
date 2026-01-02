<!--
SYNC IMPACT REPORT

Version Change: 0.0.0 → 1.0.0
Rationale: Initial constitution ratification for Todo In-Memory Python Console App

Modified Principles:
  - All principles newly defined from template

Added Sections:
  - I. Spec-Driven Development (SDD)
  - II. In-Memory Task Storage
  - III. Command-Line Interface Only
  - IV. Clean Code Principles
  - V. Technology Stack Constraint
  - Development Workflow
  - Technology Stack
  - Governance

Removed Sections:
  - None (initial creation)

Templates Requiring Updates:
  ✅ .specify/templates/plan-template.md - Constitution Check section aligns with new principles
  ✅ .specify/templates/spec-template.md - Requirements and acceptance scenarios align with CLI-only and in-memory constraints
  ✅ .specify/templates/tasks-template.md - Task structure aligns with Python project structure
  ✅ Command files - No command-specific updates needed (no command files present)

Follow-up TODOs:
  - None
-->

# Todo In-Memory Python Console App Constitution

## Core Principles

### I. Spec-Driven Development (SDD)

All development MUST follow the Spec-Driven Development workflow using Spec-Kit Plus and Claude Code. No manual coding is permitted; all implementation MUST be executed through the Agentic Dev Stack workflow.

**Rationale**: Ensures consistency, traceability, and alignment between specifications and implementation while maintaining a complete audit trail of all development decisions.

### II. In-Memory Task Storage

Task data MUST be stored in memory only. No persistent storage (database, files, etc.) is permitted in Phase I.

**Rationale**: Simplifies the initial implementation to focus on core functionality and command-line interface design without the complexity of persistence layers. Enables rapid iteration and testing.

### III. Command-Line Interface Only

The application MUST be a command-line interface (CLI) application. No graphical user interface (GUI) or web interface components are permitted.

**Rationale**: Maintains simplicity and focus on core task management functionality. CLI ensures universal accessibility and scriptability without platform-specific UI dependencies.

### IV. Clean Code Principles

All code MUST adhere to clean code principles including:
- Clear, descriptive naming conventions
- Single Responsibility Principle (SRP)
- DRY (Don't Repeat Yourself)
- Proper separation of concerns
- Comprehensive inline documentation where needed
- Proper Python project structure with organized modules

**Rationale**: Ensures maintainability, readability, and extensibility of the codebase. Facilitates collaboration and future enhancements.

### V. Technology Stack Constraint

Technology stack is strictly limited to:
- Python 3.13+ as the implementation language
- Claude Code as the development agent
- Spec-Kit Plus for specification management
- Standard Python libraries (no external dependencies unless absolutely justified)

**Rationale**: Minimizes complexity, reduces dependency management overhead, and ensures compatibility with the defined development workflow.

## Development Workflow

Development MUST follow this strict sequence:

1. **Write Specification**: Document feature requirements in `/specs/` using `/sp.specify`
2. **Generate Plan**: Create implementation plan using `/sp.plan`
3. **Break into Tasks**: Generate actionable tasks using `/sp.tasks`
4. **Implement via Claude Code**: Execute tasks through Claude Code agent
5. **Review**: Conduct process reviews, prompt reviews, and iteration reviews at appropriate checkpoints

Each stage MUST be completed and approved before proceeding to the next. No stage may be skipped.

**Rationale**: Ensures disciplined, traceable development with clear checkpoints for validation and course correction.

## Technology Stack

**Required Components**:
- Python 3.13+ (MUST)
- Claude Code agent (MUST)
- Spec-Kit Plus (MUST)

**Repository Structure** (MUST maintain):
```
.specify/memory/constitution.md    # This file
specs/                             # All specification files
  <feature>/
    spec.md                        # Feature specification
    plan.md                        # Implementation plan
    tasks.md                       # Task breakdown
history/                           # Specification history
  prompts/                         # Prompt History Records
  adr/                            # Architecture Decision Records
src/                               # Python source code
README.md                          # Setup instructions
CLAUDE.md                          # Claude Code instructions
```

## Feature Requirements

Phase I MUST implement exactly these five basic features:

1. **Add tasks** with title and description
2. **Delete tasks** by ID
3. **Update task** details
4. **View all tasks** with status indicators
5. **Mark tasks** as complete/incomplete

No additional features may be added in Phase I without constitutional amendment.

**Rationale**: Defines clear, minimal viable product scope for Phase I while preventing scope creep.

## Governance

This constitution supersedes all other development practices and preferences. All development activities, code reviews, and pull requests MUST verify compliance with these principles.

**Amendment Process**:
- Amendments require documentation in an ADR (Architecture Decision Record)
- Version must be incremented according to semantic versioning
- All dependent templates and documentation must be updated for consistency
- Amendment rationale must be explicitly documented

**Compliance**:
- All PRs MUST reference compliance with relevant constitutional principles
- Any complexity additions MUST be justified against simpler alternatives
- CLAUDE.md serves as the runtime development guidance for Claude Code agent

**Version**: 1.0.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01
