# Implementation Plan: Phase I Todo Application

**Branch**: `001-todo-phase1` | **Date**: 2026-01-07 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-todo-phase1/spec.md`

**Note**: This plan documents the architecture and design decisions for implementing the Phase I in-memory console-based todo application.

## Summary

Phase I Todo Application provides foundational task management through a console interface with in-memory storage. Users can add, view, update, delete, and mark todos as complete through a menu-driven interface. The application uses Python 3.13+ with only standard library dependencies, maintains no persistent state, and separates interface logic from business logic to enable future evolution.

**Core Operations**: Add todo, View all todos, Update todo description, Delete todo, Mark todo complete, Exit application

**Technical Approach**: Menu-driven console interface → Input validation layer → Business logic layer → In-memory storage (dictionary-based)

## Technical Context

**Language/Version**: Python 3.13 or higher
**Primary Dependencies**: Python standard library only (no external packages)
**Storage**: In-memory dictionary structure (no persistence)
**Testing**: Manual console testing against acceptance scenarios
**Target Platform**: Any platform with Python 3.13+ (Windows, Linux, macOS)
**Project Type**: Single project (console application)
**Performance Goals**: Handle 100+ todos without degradation, operations complete in <15 seconds
**Constraints**: No persistence, no external dependencies, console-only interface, deterministic behavior
**Scale/Scope**: Single-user session, up to 1000 todos per session, 500 character description limit

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Principle I: Spec-Driven Development ✅
- **Status**: PASS
- **Evidence**: Complete specification exists at specs/001-todo-phase1/spec.md with 5 user stories, 20 functional requirements, and 10 success criteria
- **Compliance**: All implementation will be generated from specifications

### Principle II: AI-Generated Implementation ✅
- **Status**: PASS
- **Evidence**: Development method explicitly requires Claude Code generation only
- **Compliance**: No manual coding permitted; all code generated from specs and plan

### Principle III: Simplicity First ✅
- **Status**: PASS
- **Evidence**: Minimal design with only required features (5 core operations), no premature optimization, standard library only
- **Compliance**: YAGNI applied - no tags, priorities, persistence, or advanced features in Phase I

### Principle IV: Evolution-Ready Design ✅
- **Status**: PASS
- **Evidence**: Clean separation between interface and business logic, simple data model extensible for future phases
- **Compliance**: Architecture allows replacing console interface and adding persistence without rewriting core logic

### Principle V: Reproducibility ✅
- **Status**: PASS
- **Evidence**: Deterministic behavior required (FR-017), all operations produce repeatable results
- **Compliance**: No random elements, no external dependencies, predictable state transitions

### Technical Constraints Compliance ✅
- **Runtime**: Python 3.13+ ✅
- **Interface**: Console only ✅
- **Storage**: In-memory only ✅
- **Dependencies**: Standard library only ✅
- **Persistence**: Explicitly prohibited ✅
- **External Services**: None ✅

**Gate Result**: ✅ PASS - All principles and constraints satisfied. Proceed to Phase 0.

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-phase1/
├── spec.md              # Feature specification (complete)
├── plan.md              # This file - implementation plan
├── research.md          # Architectural decisions and rationale
├── data-model.md        # Todo entity definition
├── quickstart.md        # How to run the application
├── contracts/           # Module interface contracts
│   ├── todo_manager.md  # TodoManager interface contract
│   ├── console_ui.md    # ConsoleUI interface contract
│   └── validator.md     # InputValidator interface contract
└── checklists/
    └── requirements.md  # Specification quality checklist (complete)
```

### Source Code (repository root)

```text
src/
├── main.py              # Application entry point
├── models/
│   └── todo.py          # Todo data class
├── services/
│   └── todo_manager.py  # Business logic for todo operations
├── ui/
│   └── console_ui.py    # Console interface and menu handling
└── utils/
    └── validator.py     # Input validation utilities

tests/
├── manual/
│   └── test_scenarios.md  # Manual test scenarios from spec
└── validation/
    └── acceptance.md      # Acceptance criteria validation checklist
```

**Structure Decision**: Single project structure selected because this is a standalone console application with no web/mobile components. The structure separates concerns into models (data), services (business logic), ui (interface), and utils (validation), enabling clean evolution to future phases where the console UI can be replaced with APIs or web interfaces without touching business logic.

## Complexity Tracking

> **No violations** - All constitution principles satisfied with simple, minimal design.

## Architecture

### System Overview

```
┌─────────────────────────────────────────────────────────┐
│                    User (Console)                        │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                  ConsoleUI (ui/)                         │
│  - Display menu                                          │
│  - Get user input                                        │
│  - Display results/errors                                │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              InputValidator (utils/)                     │
│  - Validate todo IDs                                     │
│  - Validate descriptions                                 │
│  - Sanitize input                                        │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              TodoManager (services/)                     │
│  - add_todo(description) → todo_id                       │
│  - get_all_todos() → list[Todo]                          │
│  - get_todo(todo_id) → Todo | None                       │
│  - update_todo(todo_id, description) → bool              │
│  - delete_todo(todo_id) → bool                           │
│  - complete_todo(todo_id) → bool                         │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              In-Memory Storage                           │
│  todos: dict[int, Todo]                                  │
│  next_id: int                                            │
└─────────────────────────────────────────────────────────┘
```

### Key Architectural Decisions

**Decision 1: Menu-Driven Console Interface**
- **Rationale**: Provides clear, guided user experience with numbered options. Easier for users than command-line arguments. Supports continuous operation until exit.
- **Alternative Considered**: Command-line arguments (e.g., `todo.py add "Buy milk"`)
- **Rejected Because**: Requires restarting application for each operation, less interactive, harder to discover available commands

**Decision 2: Dictionary-Based Storage with Integer Keys**
- **Rationale**: Simple, fast O(1) lookups, natural mapping of todo_id → Todo object. Easy to iterate for display.
- **Alternative Considered**: List-based storage with index as ID
- **Rejected Because**: Deleting items creates gaps in indices, requires renumbering or complex ID management

**Decision 3: Dataclass for Todo Model**
- **Rationale**: Clean, immutable-by-default representation. Type hints for clarity. Easy to extend with additional fields in future phases.
- **Alternative Considered**: Dictionary with keys (id, description, completed)
- **Rejected Because**: No type safety, error-prone, harder to maintain, doesn't support future evolution as cleanly

**Decision 4: Three-Layer Architecture (UI → Service → Model)**
- **Rationale**: Clear separation of concerns. UI can be replaced (web, API) without touching business logic. Business logic can be tested independently.
- **Alternative Considered**: Single-file monolithic script
- **Rejected Because**: Violates constitution principle IV (evolution-ready design), makes future phases require complete rewrite

**Decision 5: Explicit Input Validation Layer**
- **Rationale**: Centralized validation logic, reusable across operations, clear error messages, prevents invalid state
- **Alternative Considered**: Inline validation in each operation
- **Rejected Because**: Code duplication, inconsistent error messages, harder to maintain

**Decision 6: Auto-Incrementing Integer IDs Starting at 1**
- **Rationale**: Simple, predictable, user-friendly (no UUIDs to type), deterministic for testing
- **Alternative Considered**: UUID-based IDs
- **Rejected Because**: Harder for users to type in console, overkill for single-user in-memory application

## Command Flow

### Main Application Loop

```
START
  ↓
Initialize TodoManager
  ↓
┌─────────────────────┐
│  Display Main Menu  │
│  1. Add Todo        │
│  2. View Todos      │
│  3. Update Todo     │
│  4. Delete Todo     │
│  5. Complete Todo   │
│  6. Exit            │
└──────────┬──────────┘
           │
           ▼
    Get User Choice
           │
           ├─→ 1: Add Todo Flow
           ├─→ 2: View Todos Flow
           ├─→ 3: Update Todo Flow
           ├─→ 4: Delete Todo Flow
           ├─→ 5: Complete Todo Flow
           └─→ 6: Exit (END)
           │
           ▼
    Display Result
           │
           └─→ Loop back to Main Menu
```

### Add Todo Flow

```
User selects "Add Todo"
  ↓
Prompt: "Enter todo description:"
  ↓
Get user input
  ↓
Validate description (not empty, not whitespace-only, length ≤ 500)
  ↓
  ├─→ Invalid: Display error → Return to menu
  ↓
  └─→ Valid: Continue
      ↓
TodoManager.add_todo(description)
  ↓
Generate new ID (next_id++)
  ↓
Create Todo(id, description, completed=False)
  ↓
Store in todos dict
  ↓
Return todo_id
  ↓
Display: "Todo added successfully! ID: {todo_id}"
  ↓
Return to main menu
```

### View Todos Flow

```
User selects "View Todos"
  ↓
TodoManager.get_all_todos()
  ↓
Check if todos dict is empty
  ↓
  ├─→ Empty: Display "No todos found."
  ↓
  └─→ Not empty: Continue
      ↓
Sort todos by ID
  ↓
For each todo:
  Display: "[{id}] {description} - Status: {Completed/Incomplete}"
  ↓
Return to main menu
```

### Update Todo Flow

```
User selects "Update Todo"
  ↓
Prompt: "Enter todo ID:"
  ↓
Get user input
  ↓
Validate ID (numeric, positive integer)
  ↓
  ├─→ Invalid: Display error → Return to menu
  ↓
  └─→ Valid: Continue
      ↓
Check if todo exists
  ↓
  ├─→ Not found: Display "Todo not found." → Return to menu
  ↓
  └─→ Found: Continue
      ↓
Display current description
      ↓
Prompt: "Enter new description:"
      ↓
Get user input
      ↓
Validate description (not empty, not whitespace-only, length ≤ 500)
      ↓
      ├─→ Invalid: Display error → Return to menu
      ↓
      └─→ Valid: Continue
          ↓
TodoManager.update_todo(todo_id, new_description)
          ↓
Update todo in dict
          ↓
Display: "Todo updated successfully!"
          ↓
Return to main menu
```

### Delete Todo Flow

```
User selects "Delete Todo"
  ↓
Prompt: "Enter todo ID:"
  ↓
Get user input
  ↓
Validate ID (numeric, positive integer)
  ↓
  ├─→ Invalid: Display error → Return to menu
  ↓
  └─→ Valid: Continue
      ↓
Check if todo exists
  ↓
  ├─→ Not found: Display "Todo not found." → Return to menu
  ↓
  └─→ Found: Continue
      ↓
Display todo details
      ↓
Prompt: "Confirm deletion? (y/n):"
      ↓
Get confirmation
      ↓
      ├─→ No: Display "Deletion cancelled." → Return to menu
      ↓
      └─→ Yes: Continue
          ↓
TodoManager.delete_todo(todo_id)
          ↓
Remove from todos dict
          ↓
Display: "Todo deleted successfully!"
          ↓
Return to main menu
```

### Complete Todo Flow

```
User selects "Complete Todo"
  ↓
Prompt: "Enter todo ID:"
  ↓
Get user input
  ↓
Validate ID (numeric, positive integer)
  ↓
  ├─→ Invalid: Display error → Return to menu
  ↓
  └─→ Valid: Continue
      ↓
Check if todo exists
  ↓
  ├─→ Not found: Display "Todo not found." → Return to menu
  ↓
  └─→ Found: Continue
      ↓
Check if already completed
      ↓
      ├─→ Already completed: Display "Todo is already completed."
      ↓
      └─→ Not completed: Continue
          ↓
TodoManager.complete_todo(todo_id)
          ↓
Set completed = True
          ↓
Display: "Todo marked as complete!"
          ↓
Return to main menu
```

## Error Handling Strategy

### Input Validation Errors
- **Empty description**: "Error: Description cannot be empty."
- **Whitespace-only description**: "Error: Description cannot be only whitespace."
- **Description too long**: "Error: Description must be 500 characters or less."
- **Invalid ID format**: "Error: Please enter a valid numeric ID."
- **Negative/zero ID**: "Error: ID must be a positive number."

### Business Logic Errors
- **Todo not found**: "Error: Todo with ID {id} not found."
- **Already completed**: "Info: Todo is already marked as complete."
- **Empty list**: "No todos found. Add your first todo!"

### System Errors
- **Unexpected errors**: Catch all exceptions, display "An unexpected error occurred. Please try again.", log error details (if logging added in future)

### Error Handling Principles
1. **Never crash**: All errors caught and handled gracefully
2. **Clear messages**: User understands what went wrong and how to fix it
3. **Preserve state**: Errors don't corrupt in-memory data
4. **Return to menu**: After any error, user returns to main menu to try again

## Testing Strategy

### Manual Testing Against Acceptance Scenarios

Each user story's acceptance scenarios will be manually tested:

**User Story 1 (Add and View)**:
- Test adding todo with valid description
- Test viewing empty list
- Test viewing list with multiple todos
- Test rejecting empty description
- Test rejecting whitespace-only description

**User Story 2 (Complete)**:
- Test marking incomplete todo as complete
- Test marking already-complete todo again
- Test completing non-existent ID
- Test viewing list shows completion status correctly

**User Story 3 (Update)**:
- Test updating todo description
- Test updating non-existent ID
- Test updating with empty description
- Test other todos remain unchanged

**User Story 4 (Delete)**:
- Test deleting existing todo
- Test deleting non-existent ID
- Test deleting last todo (list becomes empty)
- Test other todos remain unchanged

**User Story 5 (Exit)**:
- Test clean exit from main menu
- Test data is lost after exit (restart shows empty list)

### Edge Case Testing

- Test with 100+ todos (performance validation)
- Test with very long descriptions (500 characters)
- Test with special characters in descriptions
- Test with rapid repeated operations
- Test with invalid menu choices
- Test with large todo IDs (1000+)

### Success Criteria Validation

Each success criterion from spec.md will be validated:
- **SC-001 to SC-005**: Time each operation to ensure <10-15 second completion
- **SC-006**: Add 100 todos and verify no performance degradation
- **SC-007**: Test all invalid inputs produce clear errors without crashes
- **SC-008**: Time application startup and exit (<2 seconds)
- **SC-009**: Repeat operations with same inputs, verify identical results
- **SC-010**: Regenerate code from specs, verify behavior unchanged

## Implementation Phases

### Phase 0: Research (Complete)
- ✅ Architectural decisions documented
- ✅ No external research needed (all requirements clear)

### Phase 1: Design (Next)
- Create data-model.md (Todo entity definition)
- Create contracts/ (module interface specifications)
- Create quickstart.md (how to run)
- Update agent context

### Phase 2: Task Breakdown (After Phase 1)
- Run `/sp.tasks` to generate tasks.md
- Tasks will be organized by user story priority (P1-P5)

### Phase 3: Implementation (After Phase 2)
- Run `/sp.implement` to generate code
- All code generated by Claude Code from specs and plan

### Phase 4: Validation (After Phase 3)
- Manual testing against acceptance scenarios
- Success criteria validation
- Edge case testing

## Forward Compatibility Considerations

### For Phase II (Persistence)
- TodoManager can be extended with save/load methods
- Storage backend can be swapped (file, SQLite, etc.)
- Business logic remains unchanged

### For Phase III (Web Interface)
- ConsoleUI can be replaced with Flask/FastAPI routes
- TodoManager becomes API backend
- Same business logic, different interface

### For Phase IV (Multi-User)
- Add user_id to Todo model
- TodoManager methods accept user_id parameter
- Storage becomes multi-tenant

### For Phase V (Advanced Features)
- Todo model extended with priority, tags, due_date fields
- TodoManager methods extended for filtering, searching
- Core CRUD operations remain unchanged

## Next Steps

1. ✅ Complete this plan.md
2. Create research.md (architectural decisions)
3. Create data-model.md (Todo entity specification)
4. Create contracts/ (module interface contracts)
5. Create quickstart.md (user guide)
6. Update agent context
7. Run `/sp.tasks` to generate task breakdown
8. Run `/sp.implement` to generate implementation code
