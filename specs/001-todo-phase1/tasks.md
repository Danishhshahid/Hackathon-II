---

description: "Task list for Phase I Todo Application implementation"
---

# Tasks: Phase I Todo Application

**Input**: Design documents from `/specs/001-todo-phase1/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Manual testing only - no automated test tasks included per specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below follow single project structure from plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure (src/, src/models/, src/services/, src/ui/, src/utils/, tests/manual/, tests/validation/)
- [X] T002 [P] Create empty __init__.py files in src/ and all subdirectories for Python package structure
- [X] T003 [P] Create .gitignore file with Python-specific ignores (__pycache__, *.pyc, .venv/, etc.)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create Todo model dataclass in src/models/todo.py with id, description, completed attributes and validation
- [X] T005 [P] Create InputValidator class in src/utils/validator.py with validate_todo_id method
- [X] T006 [P] Add validate_description method to InputValidator in src/utils/validator.py
- [X] T007 [P] Add validate_menu_choice method to InputValidator in src/utils/validator.py
- [X] T008 [P] Add validate_confirmation method to InputValidator in src/utils/validator.py
- [X] T009 [P] Add sanitize_input method to InputValidator in src/utils/validator.py
- [X] T010 Create TodoManager class in src/services/todo_manager.py with __init__ and in-memory storage setup
- [X] T011 [P] Implement add_todo method in TodoManager in src/services/todo_manager.py
- [X] T012 [P] Implement get_all_todos method in TodoManager in src/services/todo_manager.py
- [X] T013 [P] Implement get_todo method in TodoManager in src/services/todo_manager.py
- [X] T014 [P] Implement update_todo method in TodoManager in src/services/todo_manager.py
- [X] T015 [P] Implement delete_todo method in TodoManager in src/services/todo_manager.py
- [X] T016 [P] Implement complete_todo method in TodoManager in src/services/todo_manager.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Todos (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todos and view their complete list

**Independent Test**: Launch application, add multiple todos with different descriptions, view list, verify all items appear with correct IDs and status. Test empty list message. Test rejection of empty/whitespace descriptions.

### Implementation for User Story 1

- [X] T017 Create ConsoleUI class in src/ui/console_ui.py with __init__ accepting TodoManager and InputValidator dependencies
- [X] T018 [US1] Implement _display_main_menu method in ConsoleUI in src/ui/console_ui.py
- [X] T019 [US1] Implement _get_menu_choice method in ConsoleUI in src/ui/console_ui.py with validation
- [X] T020 [US1] Implement _handle_add_todo method in ConsoleUI in src/ui/console_ui.py with description validation and TodoManager.add_todo call
- [X] T021 [US1] Implement _handle_view_todos method in ConsoleUI in src/ui/console_ui.py with formatted display and empty list handling
- [X] T022 [US1] Implement _get_input helper method in ConsoleUI in src/ui/console_ui.py
- [X] T023 [US1] Implement _display_message helper method in ConsoleUI in src/ui/console_ui.py with message types (info, success, error)
- [X] T024 [US1] Implement _display_separator helper method in ConsoleUI in src/ui/console_ui.py
- [X] T025 [US1] Implement run method in ConsoleUI in src/ui/console_ui.py with main application loop and menu routing
- [X] T026 [US1] Create main.py in src/ with entry point that initializes TodoManager, InputValidator, ConsoleUI and calls run()
- [X] T027 [US1] Add welcome message and application title display to ConsoleUI.run in src/ui/console_ui.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently. Users can add todos and view their list. This is the MVP.

---

## Phase 4: User Story 2 - Mark Todos as Complete (Priority: P2)

**Goal**: Enable users to mark todos as complete to track progress

**Independent Test**: Add several todos, mark specific ones as complete, view list to verify status changes (✓ vs [ ]), confirm incomplete todos unchanged. Test completing non-existent ID. Test completing already-completed todo.

### Implementation for User Story 2

- [X] T028 [US2] Implement _handle_complete_todo method in ConsoleUI in src/ui/console_ui.py with ID validation, existence check, and TodoManager.complete_todo call
- [X] T029 [US2] Add complete todo option (option 5) to menu routing in ConsoleUI.run in src/ui/console_ui.py
- [X] T030 [US2] Update _handle_view_todos in src/ui/console_ui.py to display completion status with visual indicators ([X] for complete, [ ] for incomplete)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently. Users can add, view, and complete todos.

---

## Phase 5: User Story 3 - Update Todo Descriptions (Priority: P3)

**Goal**: Enable users to modify todo descriptions to correct mistakes or update details

**Independent Test**: Add todos, update specific descriptions, view list to verify changes, confirm other todos unchanged. Test updating non-existent ID. Test updating with empty description.

### Implementation for User Story 3

- [X] T031 [US3] Implement _handle_update_todo method in ConsoleUI in src/ui/console_ui.py with ID validation, existence check, current description display, new description validation, and TodoManager.update_todo call
- [X] T032 [US3] Add update todo option (option 3) to menu routing in ConsoleUI.run in src/ui/console_ui.py

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently. Users can add, view, complete, and update todos.

---

## Phase 6: User Story 4 - Delete Todos (Priority: P4)

**Goal**: Enable users to remove todos that are no longer needed

**Independent Test**: Add multiple todos, delete specific ones, view list to verify removal, confirm remaining todos intact with original IDs. Test deleting non-existent ID. Test deleting last todo (list becomes empty). Test deletion confirmation flow.

### Implementation for User Story 4

- [X] T033 [US4] Implement _handle_delete_todo method in ConsoleUI in src/ui/console_ui.py with ID validation, existence check, todo details display, confirmation prompt, and TodoManager.delete_todo call
- [X] T034 [US4] Add delete todo option (option 4) to menu routing in ConsoleUI.run in src/ui/console_ui.py

**Checkpoint**: At this point, User Stories 1-4 should all work independently. Users can add, view, complete, update, and delete todos.

---

## Phase 7: User Story 5 - Exit Application (Priority: P5)

**Goal**: Enable users to cleanly exit the application

**Independent Test**: Perform various operations, then exit application and verify clean termination without errors. Restart application and verify empty list (no persistence).

### Implementation for User Story 5

- [X] T035 [US5] Implement _handle_exit method in ConsoleUI in src/ui/console_ui.py that sets running flag to False and displays goodbye message
- [X] T036 [US5] Add exit option (option 6) to menu routing in ConsoleUI.run in src/ui/console_ui.py
- [X] T037 [US5] Add running flag management to ConsoleUI.run in src/ui/console_ui.py to control main loop

**Checkpoint**: All user stories should now be independently functional. Application has complete feature set.

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and validation

- [X] T038 [P] Create manual test scenarios document in tests/manual/test_scenarios.md with all acceptance scenarios from spec.md
- [X] T039 [P] Create acceptance criteria validation checklist in tests/validation/acceptance.md mapping each success criterion to validation steps
- [X] T040 Add error handling for unexpected exceptions in ConsoleUI.run in src/ui/console_ui.py with generic error message and return to menu
- [X] T041 [P] Add input sanitization (strip whitespace) to all user input capture points in ConsoleUI in src/ui/console_ui.py
- [X] T042 Verify no persistence mechanisms exist (no file I/O, no database connections) across all modules
- [X] T043 [P] Add docstrings to all public methods in src/models/todo.py following contract specifications
- [X] T044 [P] Add docstrings to all public methods in src/services/todo_manager.py following contract specifications
- [X] T045 [P] Add docstrings to all public methods in src/ui/console_ui.py following contract specifications
- [X] T046 [P] Add docstrings to all public methods in src/utils/validator.py following contract specifications
- [X] T047 Run manual validation of all 5 user stories against acceptance scenarios from spec.md
- [X] T048 Run edge case testing (100+ todos, 500 char descriptions, special characters, invalid inputs)
- [X] T049 Validate success criteria SC-001 through SC-010 from spec.md
- [X] T050 Final code review for constitution compliance (simplicity, no persistence, deterministic behavior)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Extends US1 view display but independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Independent of US1/US2
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Independent of US1/US2/US3
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - Independent of other stories

### Within Each User Story

- ConsoleUI methods can be implemented in parallel if different methods
- Main.py depends on ConsoleUI being complete (US1 only)
- Menu routing updates are sequential (add one option at a time)

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All Polish tasks marked [P] can run in parallel

---

## Parallel Example: Foundational Phase

```bash
# Launch all InputValidator methods together:
Task: "Create InputValidator class with validate_todo_id method"
Task: "Add validate_description method to InputValidator"
Task: "Add validate_menu_choice method to InputValidator"
Task: "Add validate_confirmation method to InputValidator"
Task: "Add sanitize_input method to InputValidator"

# Launch all TodoManager methods together (after class creation):
Task: "Implement add_todo method in TodoManager"
Task: "Implement get_all_todos method in TodoManager"
Task: "Implement get_todo method in TodoManager"
Task: "Implement update_todo method in TodoManager"
Task: "Implement delete_todo method in TodoManager"
Task: "Implement complete_todo method in TodoManager"
```

---

## Parallel Example: User Story 1

```bash
# Launch ConsoleUI helper methods together:
Task: "Implement _get_input helper method in ConsoleUI"
Task: "Implement _display_message helper method in ConsoleUI"
Task: "Implement _display_separator helper method in ConsoleUI"

# After helpers complete, launch main methods:
Task: "Implement _display_main_menu method in ConsoleUI"
Task: "Implement _get_menu_choice method in ConsoleUI"
Task: "Implement _handle_add_todo method in ConsoleUI"
Task: "Implement _handle_view_todos method in ConsoleUI"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Verify MVP functionality (add and view todos)

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → MVP complete! ✅
3. Add User Story 2 → Test independently → Can now complete todos ✅
4. Add User Story 3 → Test independently → Can now update todos ✅
5. Add User Story 4 → Test independently → Can now delete todos ✅
6. Add User Story 5 → Test independently → Can now exit cleanly ✅
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (MVP)
   - Developer B: User Story 2 (Complete)
   - Developer C: User Story 3 (Update)
   - Developer D: User Story 4 (Delete)
   - Developer E: User Story 5 (Exit)
3. Stories complete and integrate independently

---

## Task Summary

**Total Tasks**: 50

**Tasks by Phase**:
- Phase 1 (Setup): 3 tasks
- Phase 2 (Foundational): 13 tasks
- Phase 3 (US1 - Add/View): 11 tasks
- Phase 4 (US2 - Complete): 3 tasks
- Phase 5 (US3 - Update): 2 tasks
- Phase 6 (US4 - Delete): 2 tasks
- Phase 7 (US5 - Exit): 3 tasks
- Phase 8 (Polish): 13 tasks

**Parallel Opportunities**: 28 tasks marked [P] can run in parallel within their phase

**MVP Scope**: Phases 1-3 (27 tasks) deliver minimum viable product

**Independent Test Criteria**:
- US1: Add multiple todos, view list, verify display, test empty list, test validation
- US2: Mark todos complete, view status changes, test already-complete, test non-existent ID
- US3: Update descriptions, verify changes, test non-existent ID, test empty description
- US4: Delete todos, verify removal, test non-existent ID, test confirmation flow
- US5: Exit application, verify clean termination, verify no persistence

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- No automated tests - manual testing only per specification
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- All code generated by Claude Code from specifications (no manual coding)
