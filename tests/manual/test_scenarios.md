# Manual Test Scenarios for Phase I Todo Application

**Feature**: Phase I Todo Application
**Date**: 2026-01-07
**Purpose**: Manual testing scenarios based on acceptance criteria from spec.md

## Test Environment Setup

1. Ensure Python 3.13+ is installed
2. Navigate to project root directory
3. Run: `python src/main.py`

---

## User Story 1: Add and View Todos (Priority: P1)

### Test Scenario 1.1: Add Todo with Valid Description

**Steps**:
1. Launch application
2. Select option 1 (Add Todo)
3. Enter description: "Buy groceries"
4. Verify success message with ID: 1

**Expected Result**: Todo added successfully with ID 1

### Test Scenario 1.2: View Empty List

**Steps**:
1. Launch application (fresh start)
2. Select option 2 (View Todos)

**Expected Result**: Message "No todos found. Add your first todo!"

### Test Scenario 1.3: View Multiple Todos

**Steps**:
1. Add todo: "Buy groceries"
2. Add todo: "Call dentist"
3. Add todo: "Read book"
4. Select option 2 (View Todos)

**Expected Result**: All 3 todos displayed with IDs 1, 2, 3 and incomplete status [ ]

### Test Scenario 1.4: Reject Empty Description

**Steps**:
1. Select option 1 (Add Todo)
2. Press Enter without typing anything

**Expected Result**: Error message "Error: Description cannot be empty."

### Test Scenario 1.5: Reject Whitespace-Only Description

**Steps**:
1. Select option 1 (Add Todo)
2. Enter only spaces: "     "

**Expected Result**: Error message "Error: Description cannot be only whitespace."

---

## User Story 2: Mark Todos as Complete (Priority: P2)

### Test Scenario 2.1: Mark Incomplete Todo as Complete

**Steps**:
1. Add todo: "Buy milk"
2. Select option 5 (Complete Todo)
3. Enter ID: 1
4. View todos

**Expected Result**: Todo marked complete, displays [✓] 1. Buy milk

### Test Scenario 2.2: Mark Already-Complete Todo

**Steps**:
1. Add todo: "Task"
2. Complete todo ID 1
3. Try to complete todo ID 1 again

**Expected Result**: Info message "Info: Todo is already marked as complete."

### Test Scenario 2.3: Complete Non-Existent ID

**Steps**:
1. Select option 5 (Complete Todo)
2. Enter ID: 999

**Expected Result**: Error message "Error: Todo with ID 999 not found."

### Test Scenario 2.4: View List Shows Completion Status

**Steps**:
1. Add 3 todos
2. Complete todo ID 2
3. View todos

**Expected Result**:
- [ ] 1. First todo
- [✓] 2. Second todo
- [ ] 3. Third todo

---

## User Story 3: Update Todo Descriptions (Priority: P3)

### Test Scenario 3.1: Update Todo Description

**Steps**:
1. Add todo: "Buy milk"
2. Select option 3 (Update Todo)
3. Enter ID: 1
4. Enter new description: "Buy milk and eggs"
5. View todos

**Expected Result**: Todo description updated, ID and status preserved

### Test Scenario 3.2: Update Non-Existent ID

**Steps**:
1. Select option 3 (Update Todo)
2. Enter ID: 999

**Expected Result**: Error message "Error: Todo with ID 999 not found."

### Test Scenario 3.3: Update with Empty Description

**Steps**:
1. Add todo: "Task"
2. Select option 3 (Update Todo)
3. Enter ID: 1
4. Press Enter without typing new description

**Expected Result**: Error message "Error: Description cannot be empty."

### Test Scenario 3.4: Other Todos Remain Unchanged

**Steps**:
1. Add 3 todos
2. Update todo ID 2
3. View todos

**Expected Result**: Only todo ID 2 changed, todos 1 and 3 unchanged

---

## User Story 4: Delete Todos (Priority: P4)

### Test Scenario 4.1: Delete Existing Todo

**Steps**:
1. Add 5 todos
2. Select option 4 (Delete Todo)
3. Enter ID: 3
4. Confirm with 'y'
5. View todos

**Expected Result**: Todo ID 3 removed, 4 todos remain

### Test Scenario 4.2: Delete Non-Existent ID

**Steps**:
1. Select option 4 (Delete Todo)
2. Enter ID: 999

**Expected Result**: Error message "Error: Todo with ID 999 not found."

### Test Scenario 4.3: Delete Last Todo

**Steps**:
1. Add 1 todo
2. Delete todo ID 1
3. View todos

**Expected Result**: Empty list message displayed

### Test Scenario 4.4: Cancel Deletion

**Steps**:
1. Add todo
2. Select option 4 (Delete Todo)
3. Enter ID: 1
4. Enter 'n' for confirmation

**Expected Result**: Message "Deletion cancelled.", todo still exists

### Test Scenario 4.5: Other Todos Unchanged

**Steps**:
1. Add 3 todos
2. Delete todo ID 2
3. View todos

**Expected Result**: Todos 1 and 3 remain with original IDs

---

## User Story 5: Exit Application (Priority: P5)

### Test Scenario 5.1: Clean Exit

**Steps**:
1. Perform various operations
2. Select option 6 (Exit)

**Expected Result**: Goodbye message displayed, application terminates cleanly

### Test Scenario 5.2: No Persistence

**Steps**:
1. Add several todos
2. Exit application
3. Restart application
4. View todos

**Expected Result**: Empty list (all data lost)

---

## Edge Case Testing

### Edge Case 1: 100+ Todos Performance

**Steps**:
1. Add 100 todos
2. View list
3. Perform operations (complete, update, delete)

**Expected Result**: No performance degradation, all operations complete quickly

### Edge Case 2: 500 Character Description

**Steps**:
1. Add todo with exactly 500 characters
2. View todo

**Expected Result**: Todo added successfully, full description displayed

### Edge Case 3: 501 Character Description

**Steps**:
1. Try to add todo with 501 characters

**Expected Result**: Error message "Error: Description must be 500 characters or less."

### Edge Case 4: Special Characters

**Steps**:
1. Add todo: "Email john@example.com re: meeting #1"
2. View todo

**Expected Result**: Special characters displayed correctly

### Edge Case 5: Invalid Menu Choice

**Steps**:
1. Enter 'abc' at menu prompt
2. Enter '0' at menu prompt
3. Enter '7' at menu prompt

**Expected Result**: Error messages for each invalid choice

### Edge Case 6: Large Todo IDs

**Steps**:
1. Add 1000 todos
2. Complete todo ID 1000
3. View todos

**Expected Result**: Large IDs handled correctly

---

## Success Criteria Validation

### SC-001: Add Todo in Under 10 Seconds

**Test**: Time from menu prompt to confirmation
**Expected**: < 10 seconds

### SC-002: View List in Under 5 Seconds

**Test**: Time to display complete list
**Expected**: < 5 seconds

### SC-003: Complete Todo in Under 10 Seconds

**Test**: Time from menu prompt to confirmation
**Expected**: < 10 seconds

### SC-004: Update Todo in Under 15 Seconds

**Test**: Time from menu prompt to confirmation
**Expected**: < 15 seconds

### SC-005: Delete Todo in Under 10 Seconds

**Test**: Time from menu prompt to confirmation
**Expected**: < 10 seconds

### SC-006: Handle 100+ Todos

**Test**: Add 100 todos, verify no degradation
**Expected**: All operations remain fast

### SC-007: No Crashes on Invalid Input

**Test**: Try all invalid input scenarios
**Expected**: Clear error messages, no crashes

### SC-008: Start/Exit in Under 2 Seconds

**Test**: Time application startup and exit
**Expected**: < 2 seconds each

### SC-009: Deterministic Behavior

**Test**: Repeat operations with same inputs
**Expected**: Identical results every time

### SC-010: Regenerable from Specs

**Test**: Regenerate code, verify behavior unchanged
**Expected**: All functionality works identically

---

## Test Execution Checklist

- [ ] All User Story 1 scenarios passed
- [ ] All User Story 2 scenarios passed
- [ ] All User Story 3 scenarios passed
- [ ] All User Story 4 scenarios passed
- [ ] All User Story 5 scenarios passed
- [ ] All edge cases tested
- [ ] All success criteria validated
- [ ] No crashes or unexpected errors
- [ ] All error messages clear and helpful
- [ ] Application behavior deterministic
