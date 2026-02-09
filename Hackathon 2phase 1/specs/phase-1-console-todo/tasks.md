# Tasks: Phase I – In-Memory Python Console Todo App

**Input**: Design documents from `specs/phase-1-console-todo/`
**Prerequisites**: plan.md ✅, spec.md ✅, research.md ✅, data-model.md ✅, contracts/ ✅

**Tests**: Per SC-005, 80%+ test coverage is REQUIRED. All test tasks are mandatory for this feature.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `- [ ] [ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3, US4)
- All tasks include exact file paths

## Path Conventions

**Single project structure** (per plan.md):
- Source code: `src/`
- Tests: `tests/`
- Modules: `src/main.py`, `src/todo_manager.py`, `src/display.py`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and environment setup

- [ ] T001 Create project directory structure (src/, tests/, specs/, history/, .specify/)
- [ ] T002 Initialize Python project with pyproject.toml for UV package manager
- [ ] T003 [P] Create .gitignore for Python (__pycache__, .venv, *.pyc, .coverage, htmlcov/)
- [ ] T004 [P] Create README.md with installation, usage, and testing instructions
- [ ] T005 [P] Set up Python virtual environment with UV (uv venv)

**Checkpoint**: Project structure ready for implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure and test framework that MUST be complete before ANY user story implementation

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T006 Create test_todo_manager.py with unittest setup and teardown for todo_manager tests
- [ ] T007 Create test_display.py with unittest setup for display tests
- [ ] T008 Create test_integration.py with unittest setup for end-to-end workflow tests
- [ ] T009 Configure coverage.py for 80%+ test coverage tracking (create .coveragerc)

**Checkpoint**: Test infrastructure ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Create and View Todos (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todos and view them in a list, providing the foundational CRUD operations for task tracking

**Independent Test**: Launch app, add a todo with title "Buy groceries", view list, verify todo appears with ID=1, title="Buy groceries", status="pending"

**Why this is MVP**: Without create+view, the app provides zero value. This is the absolute minimum viable product.

### Tests for User Story 1 (TDD - Write First, Ensure FAIL)

> **CRITICAL**: Write these tests FIRST, run them, confirm they FAIL before implementing

- [ ] T010 [P] [US1] Write test_add_todo_success() in tests/test_todo_manager.py
- [ ] T011 [P] [US1] Write test_add_todo_empty_title() in tests/test_todo_manager.py
- [ ] T012 [P] [US1] Write test_add_todo_title_too_long() in tests/test_todo_manager.py
- [ ] T013 [P] [US1] Write test_add_todo_title_with_newline() in tests/test_todo_manager.py
- [ ] T014 [P] [US1] Write test_view_all_todos_empty() in tests/test_todo_manager.py
- [ ] T015 [P] [US1] Write test_view_all_todos_multiple() in tests/test_todo_manager.py
- [ ] T016 [P] [US1] Write test_validate_title_valid() in tests/test_todo_manager.py
- [ ] T017 [P] [US1] Write test_validate_title_invalid_cases() in tests/test_todo_manager.py
- [ ] T018 [P] [US1] Write test_id_generation_uniqueness() in tests/test_todo_manager.py
- [ ] T019 [P] [US1] Write test_format_todo_output() in tests/test_display.py
- [ ] T020 [P] [US1] Write test_display_todos_empty_list() in tests/test_display.py
- [ ] T021 [P] [US1] Write test_display_todos_multiple() in tests/test_display.py
- [ ] T022 [US1] Run tests for User Story 1 - verify all FAIL (python -m unittest discover -s tests -k "US1")

### Implementation for User Story 1

**Business Logic (todo_manager.py)**:
- [ ] T023 [P] [US1] Implement global state (todos dict, next_id counter) in src/todo_manager.py
- [ ] T024 [P] [US1] Implement validate_title() function in src/todo_manager.py
- [ ] T025 [US1] Implement generate_id() function in src/todo_manager.py (depends on T023)
- [ ] T026 [US1] Implement add_todo(title) function in src/todo_manager.py (depends on T024, T025)
- [ ] T027 [US1] Implement view_all_todos() function in src/todo_manager.py (depends on T023)
- [ ] T028 [US1] Implement get_todos_count() helper function in src/todo_manager.py (depends on T023)

**Presentation Layer (display.py)**:
- [ ] T029 [P] [US1] Implement display_menu() function in src/display.py
- [ ] T030 [P] [US1] Implement display_header(text) function in src/display.py
- [ ] T031 [P] [US1] Implement display_separator() function in src/display.py
- [ ] T032 [P] [US1] Implement display_success(message) function in src/display.py
- [ ] T033 [P] [US1] Implement display_error(message) function in src/display.py
- [ ] T034 [P] [US1] Implement get_user_input(prompt) function in src/display.py
- [ ] T035 [US1] Implement format_todo(id, todo) function in src/display.py
- [ ] T036 [US1] Implement display_todos(todos_list) function in src/display.py (depends on T035)

**Orchestration (main.py)**:
- [ ] T037 [US1] Implement display_welcome() function in src/main.py
- [ ] T038 [US1] Implement handle_add_todo() function in src/main.py (depends on T026, T032, T033, T034)
- [ ] T039 [US1] Implement handle_view_all_todos() function in src/main.py (depends on T027, T036)
- [ ] T040 [US1] Implement main() entry point and basic menu loop scaffold in src/main.py (depends on T029, T037)
- [ ] T041 [US1] Wire menu options 1 (Add) and 2 (View) to handlers in src/main.py (depends on T038, T039, T040)

**Validation**:
- [ ] T042 [US1] Run tests for User Story 1 - verify all PASS (python -m unittest discover -s tests -k "US1" or similar)
- [ ] T043 [US1] Manual acceptance test: Launch app, add 3 todos, view list, verify all appear correctly
- [ ] T044 [US1] Manual edge case test: Try adding empty title, title with 201 chars, title with newline - verify error messages

**Checkpoint**: User Story 1 complete and independently testable. App provides MVP value (create + view todos).

---

## Phase 4: User Story 2 - Mark Todos as Complete (Priority: P2)

**Goal**: Enable users to mark todos as complete, allowing progress tracking and distinguishing finished from pending tasks

**Independent Test**: Add todo "Test task", mark it complete by ID, verify status changes from "pending" to "complete"

**Depends On**: User Story 1 (need add/view functionality)

### Tests for User Story 2 (TDD - Write First, Ensure FAIL)

- [ ] T045 [P] [US2] Write test_mark_todo_complete_success() in tests/test_todo_manager.py
- [ ] T046 [P] [US2] Write test_mark_todo_complete_nonexistent_id() in tests/test_todo_manager.py
- [ ] T047 [P] [US2] Write test_mark_todo_complete_idempotent() in tests/test_todo_manager.py
- [ ] T048 [P] [US2] Write test_integration_add_then_complete() in tests/test_integration.py
- [ ] T049 [US2] Run tests for User Story 2 - verify all FAIL

### Implementation for User Story 2

- [ ] T050 [US2] Implement mark_todo_complete(todo_id) function in src/todo_manager.py
- [ ] T051 [US2] Implement get_integer_input(prompt) function in src/display.py (for ID input with validation)
- [ ] T052 [US2] Implement handle_mark_complete() function in src/main.py (depends on T050, T051)
- [ ] T053 [US2] Wire menu option 5 (Mark complete) to handler in src/main.py (depends on T052)
- [ ] T054 [US2] Run tests for User Story 2 - verify all PASS
- [ ] T055 [US2] Manual acceptance test: Add todo, mark complete, view list, verify status="complete"

**Checkpoint**: User Stories 1 AND 2 both work independently. Users can now track progress.

---

## Phase 5: User Story 3 - Update Todo Details (Priority: P3)

**Goal**: Enable users to update todo titles to correct mistakes or refine descriptions

**Independent Test**: Add todo "Old title", update it to "New title", verify title changes while ID and status remain unchanged

**Depends On**: User Story 1 (need add/view functionality)

### Tests for User Story 3 (TDD - Write First, Ensure FAIL)

- [ ] T056 [P] [US3] Write test_update_todo_success() in tests/test_todo_manager.py
- [ ] T057 [P] [US3] Write test_update_todo_nonexistent_id() in tests/test_todo_manager.py
- [ ] T058 [P] [US3] Write test_update_todo_empty_title() in tests/test_todo_manager.py
- [ ] T059 [P] [US3] Write test_update_todo_preserves_status() in tests/test_todo_manager.py
- [ ] T060 [P] [US3] Write test_integration_add_update_view() in tests/test_integration.py
- [ ] T061 [US3] Run tests for User Story 3 - verify all FAIL

### Implementation for User Story 3

- [ ] T062 [US3] Implement update_todo(todo_id, new_title) function in src/todo_manager.py
- [ ] T063 [US3] Implement handle_update_todo() function in src/main.py (depends on T062, T051 from US2)
- [ ] T064 [US3] Wire menu option 3 (Update) to handler in src/main.py (depends on T063)
- [ ] T065 [US3] Run tests for User Story 3 - verify all PASS
- [ ] T066 [US3] Manual acceptance test: Add todo, update title, verify change, verify ID/status unchanged

**Checkpoint**: User Stories 1, 2, AND 3 all work independently. Users can now refine todos.

---

## Phase 6: User Story 4 - Delete Todos (Priority: P4)

**Goal**: Enable users to delete irrelevant todos to keep the list clean and focused

**Independent Test**: Add 3 todos, delete middle one by ID, verify it's removed and others remain

**Depends On**: User Story 1 (need add/view functionality)

### Tests for User Story 4 (TDD - Write First, Ensure FAIL)

- [ ] T067 [P] [US4] Write test_delete_todo_success() in tests/test_todo_manager.py
- [ ] T068 [P] [US4] Write test_delete_todo_nonexistent_id() in tests/test_todo_manager.py
- [ ] T069 [P] [US4] Write test_delete_last_todo() in tests/test_todo_manager.py
- [ ] T070 [P] [US4] Write test_integration_add_delete_view() in tests/test_integration.py
- [ ] T071 [US4] Run tests for User Story 4 - verify all FAIL

### Implementation for User Story 4

- [ ] T072 [US4] Implement delete_todo(todo_id) function in src/todo_manager.py
- [ ] T073 [US4] Implement handle_delete_todo() function in src/main.py (depends on T072, T051 from US2)
- [ ] T074 [US4] Wire menu option 4 (Delete) to handler in src/main.py (depends on T073)
- [ ] T075 [US4] Run tests for User Story 4 - verify all PASS
- [ ] T076 [US4] Manual acceptance test: Add 3 todos, delete one, verify removal, verify others intact

**Checkpoint**: All 4 user stories complete and independently functional. Full CRUD + complete operations available.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Final touches, documentation, and quality gates that affect multiple user stories

- [ ] T077 [US1] Implement handle_quit() function and display_goodbye() in src/main.py and src/display.py
- [ ] T078 [US1] Wire menu option 6 (Quit) to handler and exit loop in src/main.py
- [ ] T079 [P] Add type hints to all functions across src/todo_manager.py, src/display.py, src/main.py
- [ ] T080 [P] Add docstrings to all public functions across all src/ modules
- [ ] T081 [P] Write test_validation.py with comprehensive edge case tests (unicode, special chars, boundary values)
- [ ] T082 Run complete test suite and verify 80%+ coverage (coverage run -m unittest discover -s tests && coverage report)
- [ ] T083 [P] Run black formatter on src/ and tests/ directories (black src/ tests/)
- [ ] T084 [P] Run flake8 linter and fix all violations (flake8 src/ tests/)
- [ ] T085 [P] Run mypy type checker and fix all type errors (mypy src/)
- [ ] T086 Create comprehensive README.md with quickstart, usage, testing, troubleshooting (reference specs/phase-1-console-todo/quickstart.md)
- [ ] T087 Run full manual acceptance test following specs/phase-1-console-todo/quickstart.md workflow examples
- [ ] T088 Verify all Success Criteria from spec.md (SC-001 through SC-008)

**Checkpoint**: Production-ready Phase I application. All quality gates passed.

---

## Dependencies & Execution Order

### Phase Dependencies

```
Phase 1 (Setup)
    ↓
Phase 2 (Foundational) ← BLOCKS all user stories
    ↓
    ├──→ Phase 3 (US1 - P1) ← MVP, required first
    │        ↓ (depends on US1 for add/view)
    │        ├──→ Phase 4 (US2 - P2) [can run parallel with US3, US4 after US1]
    │        ├──→ Phase 5 (US3 - P3) [can run parallel with US2, US4 after US1]
    │        └──→ Phase 6 (US4 - P4) [can run parallel with US2, US3 after US1]
    ↓
Phase 7 (Polish) ← After all desired user stories complete
```

### User Story Dependencies

- **User Story 1 (P1)**: No dependencies on other stories - **MUST BE FIRST** (MVP foundation)
- **User Story 2 (P2)**: Depends on US1 (needs add/view to test mark complete)
- **User Story 3 (P3)**: Depends on US1 (needs add/view to test update)
- **User Story 4 (P4)**: Depends on US1 (needs add/view to test delete)

**After US1 completes**: US2, US3, US4 can proceed in parallel (if team capacity allows)

### Within Each User Story (TDD Flow)

1. Write tests FIRST → Run tests → Confirm FAIL ✅
2. Implement business logic (todo_manager.py)
3. Implement presentation (display.py)
4. Implement orchestration (main.py)
5. Wire menu options
6. Run tests → Confirm PASS ✅
7. Manual acceptance testing

### Parallel Opportunities

**Phase 1 - Setup** (5 tasks can run in parallel):
- T003 (.gitignore), T004 (README), T005 (venv setup) - different files, independent

**Phase 2 - Foundational** (no parallelism - small phase, sequential safer):
- Test file creation is fast, run sequentially

**Phase 3 - US1 Tests** (12 test tasks can run in parallel):
- T010-T021 all write to different test functions, fully independent

**Phase 3 - US1 Business Logic** (2 tasks can run in parallel):
- T023 (global state) and T024 (validate_title) - different functions, no dependencies

**Phase 3 - US1 Display** (7 tasks can run in parallel):
- T029-T034 all write different functions in display.py, fully independent

**Phase 4-6 - US2/US3/US4** (after US1 complete):
- All three user stories can be developed in parallel by different developers/sessions

**Phase 7 - Polish** (8 tasks can run in parallel):
- T079 (type hints), T080 (docstrings), T081 (validation tests), T083 (black), T084 (flake8), T085 (mypy) - all independent

---

## Parallel Example: User Story 1 Tests

```bash
# Launch all test-writing tasks for User Story 1 in parallel (TDD):
Task 1: "Write test_add_todo_success() in tests/test_todo_manager.py"
Task 2: "Write test_add_todo_empty_title() in tests/test_todo_manager.py"
Task 3: "Write test_add_todo_title_too_long() in tests/test_todo_manager.py"
Task 4: "Write test_add_todo_title_with_newline() in tests/test_todo_manager.py"
Task 5: "Write test_view_all_todos_empty() in tests/test_todo_manager.py"
Task 6: "Write test_view_all_todos_multiple() in tests/test_todo_manager.py"
Task 7: "Write test_validate_title_valid() in tests/test_todo_manager.py"
Task 8: "Write test_validate_title_invalid_cases() in tests/test_todo_manager.py"
Task 9: "Write test_id_generation_uniqueness() in tests/test_todo_manager.py"
Task 10: "Write test_format_todo_output() in tests/test_display.py"
Task 11: "Write test_display_todos_empty_list() in tests/test_display.py"
Task 12: "Write test_display_todos_multiple() in tests/test_display.py"

# All write to different test functions - can execute concurrently
```

---

## Parallel Example: User Story 1 Display Layer

```bash
# Launch all display.py function implementations in parallel:
Task 1: "Implement display_menu() function in src/display.py"
Task 2: "Implement display_header(text) function in src/display.py"
Task 3: "Implement display_separator() function in src/display.py"
Task 4: "Implement display_success(message) function in src/display.py"
Task 5: "Implement display_error(message) function in src/display.py"
Task 6: "Implement get_user_input(prompt) function in src/display.py"

# All write different functions - can execute concurrently
```

---

## Parallel Example: Multiple User Stories (After US1)

```bash
# After User Story 1 (MVP) is complete, parallelize remaining stories:
Developer/Agent A: "Implement User Story 2 (Mark Complete) - Tasks T045-T055"
Developer/Agent B: "Implement User Story 3 (Update) - Tasks T056-T066"
Developer/Agent C: "Implement User Story 4 (Delete) - Tasks T067-T076"

# All stories build on US1 foundation but are independently testable
```

---

## Implementation Strategy

### Strategy 1: MVP First (Recommended for Solo Developer)

**Fastest path to working application**:

1. ✅ Complete Phase 1: Setup (T001-T005) → ~10 minutes
2. ✅ Complete Phase 2: Foundational (T006-T009) → ~15 minutes
3. ✅ Complete Phase 3: User Story 1 (T010-T044) → ~2-3 hours
4. 🎯 **STOP and VALIDATE**: You now have MVP! Test independently:
   - Launch app
   - Add 3 todos
   - View list
   - Verify all operations work
5. ✅ Optional: Add US2 (mark complete) → +45 minutes
6. ✅ Optional: Add US3 (update) → +45 minutes
7. ✅ Optional: Add US4 (delete) → +45 minutes
8. ✅ Complete Phase 7: Polish (T077-T088) → ~1 hour

**Total Time Estimate**:
- MVP only (US1): ~3 hours
- MVP + all features: ~6-7 hours

---

### Strategy 2: Incremental Delivery (Recommended for Team)

**Delivers value continuously**:

1. Team completes Setup + Foundational together → Foundation ready
2. **Iteration 1**: Implement User Story 1 → Test → Deploy/Demo (MVP! ✅)
3. **Iteration 2**: Add User Story 2 → Test → Deploy/Demo (Now with progress tracking! ✅)
4. **Iteration 3**: Add User Story 3 → Test → Deploy/Demo (Now with editing! ✅)
5. **Iteration 4**: Add User Story 4 → Test → Deploy/Demo (Full feature set! ✅)
6. **Final Polish**: Quality gates → Production-ready release

**Benefits**:
- Each iteration adds value without breaking previous stories
- Can stop at any iteration if time-boxed
- Users get hands-on feedback at each stage

---

### Strategy 3: Parallel Team (Recommended for Fast Delivery)

**With 3-4 developers**:

1. **Week 1 Day 1-2**: Entire team completes Setup + Foundational together
2. **Week 1 Day 3-5**: Once Foundational is done:
   - Developer A: User Story 1 (MVP) → Must finish first
   - Developer B: Start writing tests for US2/US3/US4 in parallel
3. **Week 2**: After US1 complete:
   - Developer A: Polish + integration
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
4. **Week 2 End**: All stories merge, integration testing, final polish

---

## Notes

### Task Format Compliance

✅ All tasks follow required format: `- [ ] [ID] [P?] [Story?] Description with file path`

**Examples from this file**:
- ✅ `- [ ] T001 Create project directory structure...`
- ✅ `- [ ] T010 [P] [US1] Write test_add_todo_success() in tests/test_todo_manager.py`
- ✅ `- [ ] T050 [US2] Implement mark_todo_complete(todo_id) function in src/todo_manager.py`

### Test-Driven Development (TDD)

**CRITICAL**: This project requires TDD workflow:
1. Write test → Run test → Test FAILS ✅
2. Implement code → Run test → Test PASSES ✅
3. Refactor if needed → Tests still pass ✅

**Never skip the RED phase**. If tests pass before implementation, the test is wrong.

### Commit Strategy

**Recommended commit points**:
- After each phase completion
- After each user story completion
- After tests pass for a story
- After manual acceptance test passes
- Before starting next user story

**Avoid**:
- Committing failing tests without marking as WIP
- Large commits spanning multiple user stories
- Committing code that doesn't pass linting/type checking (after polish phase)

### Success Criteria Validation

**Before marking Phase 7 complete, verify ALL success criteria from spec.md**:

- ✅ **SC-001**: All 5 operations work correctly (add, view, update, delete, mark complete)
- ✅ **SC-002**: Graceful error handling with appropriate messages, never crashes
- ✅ **SC-003**: PEP 8 linting passes (flake8) with zero violations
- ✅ **SC-004**: Project structure follows Spec-Kit Plus standards
- ✅ **SC-005**: Unit tests achieve 80%+ code coverage (coverage.py)
- ✅ **SC-006**: README provides clear installation and usage instructions
- ✅ **SC-007**: Development follows spec-driven workflow (this tasks.md)
- ✅ **SC-008**: Application performs all user stories independently

### Anti-Patterns to Avoid

❌ **Don't**: Skip writing tests first (TDD violation)
❌ **Don't**: Implement multiple user stories in same commit
❌ **Don't**: Create dependencies between user stories that break independence
❌ **Don't**: Write vague tasks without file paths
❌ **Don't**: Parallelize tasks that modify the same file/function
❌ **Don't**: Skip manual acceptance testing per user story

✅ **Do**: Follow TDD (red → green → refactor)
✅ **Do**: Keep user stories independent
✅ **Do**: Commit atomically per task or logical group
✅ **Do**: Test each user story independently before moving to next
✅ **Do**: Run full test suite before marking phase complete

---

**Total Tasks**: 88
**Parallel Opportunities**: 35+ tasks can run in parallel (marked with [P])
**User Stories**: 4 (US1-US4 in priority order P1-P4)
**MVP Scope**: Phase 1 + Phase 2 + Phase 3 (User Story 1 only) = 44 tasks
**Estimated MVP Time**: 3-4 hours for solo developer following TDD

**Ready for**: `/sp.implement` command to begin TDD implementation workflow

---

**Generated**: 2026-01-01
**Feature**: phase-1-console-todo
**Spec**: specs/phase-1-console-todo/spec.md
**Plan**: specs/phase-1-console-todo/plan.md
