# Research & Architectural Decisions

**Feature**: Phase I Todo Application
**Date**: 2026-01-07
**Status**: Complete

## Overview

This document consolidates all architectural decisions and research findings for the Phase I Todo Application. All decisions align with the Evolution of Todo Constitution principles and support forward compatibility with future phases.

## Key Architectural Decisions

### Decision 1: Menu-Driven Console Interface

**Context**: Need to choose between menu-driven interface vs command-line arguments for user interaction.

**Decision**: Implement menu-driven console interface with numbered options.

**Rationale**:
- Provides clear, guided user experience
- Easier for users to discover available commands
- Supports continuous operation without restarting application
- Better for interactive workflows (add multiple todos in one session)
- Aligns with console-only constraint while maximizing usability

**Alternatives Considered**:
1. **Command-line arguments** (e.g., `python todo.py add "Buy milk"`)
   - Rejected: Requires restarting application for each operation
   - Rejected: Less discoverable (users must know commands)
   - Rejected: Poor for interactive workflows

2. **REPL-style command interpreter** (e.g., `> add Buy milk`)
   - Rejected: More complex to implement
   - Rejected: Requires command parsing logic
   - Rejected: Violates simplicity principle for Phase I

**Impact**: Affects ui/console_ui.py implementation. Future phases can add CLI arguments alongside menu interface.

---

### Decision 2: Dictionary-Based In-Memory Storage

**Context**: Need to choose data structure for storing todos in memory.

**Decision**: Use Python dictionary with integer keys (todo_id → Todo object).

**Rationale**:
- O(1) lookup, insert, delete operations
- Natural mapping of ID to todo object
- Easy to iterate for display (sorted by keys)
- Simple to implement and understand
- No gaps in IDs when items deleted (IDs are permanent)

**Alternatives Considered**:
1. **List-based storage** (index as ID)
   - Rejected: Deleting items creates gaps or requires renumbering
   - Rejected: O(n) lookup by ID
   - Rejected: Complex ID management

2. **OrderedDict** for insertion order
   - Rejected: Unnecessary complexity (can sort dict keys for display)
   - Rejected: No significant benefit over regular dict in Python 3.7+

**Impact**: Affects services/todo_manager.py storage implementation. Future phases can swap storage backend without changing interface.

---

### Decision 3: Dataclass for Todo Model

**Context**: Need to choose representation for Todo entity.

**Decision**: Use Python dataclass with type hints.

**Rationale**:
- Clean, readable representation
- Type hints for IDE support and clarity
- Immutable by default (frozen=True)
- Easy to extend with additional fields in future phases
- Built-in __repr__, __eq__ for debugging and testing

**Alternatives Considered**:
1. **Dictionary** with keys (id, description, completed)
   - Rejected: No type safety
   - Rejected: Error-prone (typos in key names)
   - Rejected: Harder to maintain and evolve

2. **NamedTuple**
   - Rejected: Less flexible for future extensions
   - Rejected: No default values support

3. **Regular class** with __init__
   - Rejected: More boilerplate code
   - Rejected: Violates simplicity principle

**Impact**: Affects models/todo.py. Dataclass can be extended with priority, tags, dates in future phases without breaking existing code.

---

### Decision 4: Three-Layer Architecture

**Context**: Need to choose application structure and separation of concerns.

**Decision**: Implement three-layer architecture: UI → Service → Model.

**Layers**:
1. **UI Layer** (ui/console_ui.py): Menu display, user input, output formatting
2. **Service Layer** (services/todo_manager.py): Business logic, CRUD operations
3. **Model Layer** (models/todo.py): Data representation

**Rationale**:
- Clear separation of concerns
- UI can be replaced (web, API) without touching business logic
- Business logic testable independently of UI
- Aligns with Evolution-Ready Design principle (Constitution IV)
- Enables future phases to add new interfaces without rewriting core logic

**Alternatives Considered**:
1. **Single-file monolithic script**
   - Rejected: Violates evolution-ready design principle
   - Rejected: Makes future phases require complete rewrite
   - Rejected: Poor maintainability

2. **Two-layer** (UI + combined service/model)
   - Rejected: Insufficient separation for future evolution
   - Rejected: Business logic coupled to data representation

**Impact**: Affects entire project structure. Critical for forward compatibility with Phases II-V.

---

### Decision 5: Explicit Input Validation Layer

**Context**: Need to decide where and how to validate user input.

**Decision**: Create dedicated InputValidator utility class in utils/validator.py.

**Rationale**:
- Centralized validation logic (DRY principle)
- Reusable across all operations
- Consistent error messages
- Easy to test independently
- Prevents invalid state from reaching business logic

**Alternatives Considered**:
1. **Inline validation** in each UI method
   - Rejected: Code duplication
   - Rejected: Inconsistent error messages
   - Rejected: Harder to maintain

2. **Validation in TodoManager** (service layer)
   - Rejected: Mixes business logic with input validation
   - Rejected: Service layer should assume valid inputs

**Impact**: Affects utils/validator.py and ui/console_ui.py. Validation logic can be extended for future field types (dates, priorities).

---

### Decision 6: Auto-Incrementing Integer IDs

**Context**: Need to choose ID generation strategy for todos.

**Decision**: Use auto-incrementing integers starting at 1.

**Rationale**:
- Simple and predictable
- User-friendly (easy to type in console)
- Deterministic (supports reproducibility principle)
- No external dependencies (no UUID library needed)
- IDs never reused (even after deletion)

**Alternatives Considered**:
1. **UUID-based IDs**
   - Rejected: Harder for users to type in console
   - Rejected: Overkill for single-user in-memory application
   - Rejected: Not deterministic (violates reproducibility)

2. **Reuse IDs after deletion**
   - Rejected: Confusing for users
   - Rejected: Potential for errors if user references old ID

**Impact**: Affects services/todo_manager.py ID generation. Future phases can switch to UUIDs for multi-user scenarios while maintaining integer IDs as display IDs.

---

### Decision 7: No Confirmation for Add/Update/Complete

**Context**: Need to decide which operations require confirmation prompts.

**Decision**: Only delete operation requires confirmation. Add, update, and complete operations execute immediately.

**Rationale**:
- Delete is destructive and irreversible
- Add/update/complete are easily reversible (can delete, update again, or accept completed state)
- Reduces friction for common operations
- Aligns with user expectations (most todo apps don't confirm add/complete)

**Alternatives Considered**:
1. **Confirm all operations**
   - Rejected: Too much friction
   - Rejected: Slows down common workflows

2. **No confirmation for any operation**
   - Rejected: Delete is too destructive without confirmation
   - Rejected: User might accidentally delete important todos

**Impact**: Affects ui/console_ui.py flow for delete operation only.

---

## Technology Stack

### Language: Python 3.13+

**Rationale**:
- Specified in constitution and spec
- Modern Python features (type hints, dataclasses, match statements)
- Cross-platform compatibility
- No compilation required (fast iteration)

### Dependencies: Standard Library Only

**Rationale**:
- Constitution constraint (no external dependencies in Phase I)
- Simplicity principle (no dependency management)
- Fast startup (no package installation)
- Reduces complexity and potential issues

**Standard Library Modules Used**:
- `dataclasses`: For Todo model
- `typing`: For type hints
- `sys`: For exit handling
- No other imports needed

---

## Design Patterns

### Pattern 1: Repository Pattern (Simplified)

**Usage**: TodoManager acts as repository for Todo entities.

**Rationale**: Abstracts storage implementation, enables future persistence layer without changing interface.

### Pattern 2: Facade Pattern

**Usage**: ConsoleUI provides simplified interface to TodoManager operations.

**Rationale**: Hides complexity of validation and error handling from user, provides clean menu-driven experience.

### Pattern 3: Validator Pattern

**Usage**: InputValidator centralizes all validation logic.

**Rationale**: Single responsibility, reusable, testable, consistent error messages.

---

## Error Handling Strategy

### Approach: Graceful Degradation

**Principles**:
1. Never crash the application
2. Always return to main menu after error
3. Provide clear, actionable error messages
4. Preserve in-memory state (no corruption)

**Implementation**:
- Try-except blocks around all user input
- Validation before business logic execution
- Specific error messages for each failure mode
- Generic fallback for unexpected errors

---

## Testing Strategy

### Approach: Manual Console Testing

**Rationale**:
- No automated testing in Phase I (simplicity principle)
- Manual testing sufficient for console application
- Acceptance scenarios provide clear test cases
- Success criteria provide measurable validation

**Test Coverage**:
- All 5 user stories with acceptance scenarios
- All edge cases from spec
- All error conditions
- Performance validation (100+ todos)

---

## Forward Compatibility Analysis

### Phase II (Persistence)
- **Change**: Add file/database storage
- **Impact**: Modify TodoManager to load/save on startup/shutdown
- **Preserved**: All business logic, UI, validation unchanged

### Phase III (Web Interface)
- **Change**: Add Flask/FastAPI routes
- **Impact**: Replace ConsoleUI with web handlers
- **Preserved**: TodoManager, models, validation unchanged

### Phase IV (Multi-User)
- **Change**: Add user authentication and user_id to todos
- **Impact**: Extend Todo model, add user_id parameter to TodoManager methods
- **Preserved**: Core CRUD operations unchanged

### Phase V (Advanced Features)
- **Change**: Add priorities, tags, due dates, search
- **Impact**: Extend Todo model, add new TodoManager methods
- **Preserved**: Existing operations continue to work

---

## Risks and Mitigations

### Risk 1: Performance with Large Todo Lists
- **Mitigation**: Dictionary provides O(1) operations, tested with 100+ todos
- **Threshold**: Performance degradation expected only beyond 10,000 todos (out of scope for Phase I)

### Risk 2: User Input Validation Gaps
- **Mitigation**: Comprehensive InputValidator with explicit checks for all edge cases
- **Testing**: Manual testing of all invalid input scenarios

### Risk 3: Future Phase Compatibility
- **Mitigation**: Three-layer architecture with clear interfaces
- **Validation**: Forward compatibility analysis for each future phase

---

## Conclusion

All architectural decisions align with constitution principles and support the Evolution of Todo roadmap. The design is simple, deterministic, and evolution-ready. No external research or dependencies required. Ready to proceed to data model and contract definitions.
