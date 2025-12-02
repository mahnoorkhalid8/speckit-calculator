# Tasks: Simple Calculator

**Input**: Design documents from `/specs/001-calculator-basic-ops/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Tests**: The calculator functions are already implemented in calculator.py and unit tests are in test_calculator.py. Tasks will focus on running and verifying these existing tests and functionality.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- Single project: src/, tests/ at repository root
- Paths used below follow the web app structure defined in `plan.md`

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Verify the existence of core files.

- T001 Verify calculator.py exists
- T002 Verify test_calculator.py exists

---

## Phase 3: User Story 1 - Perform Basic Arithmetic (Priority: P1) 🎯 MVP

**Goal**: Users can input two numbers into separate input fields and select an arithmetic operator to receive the calculated result, including handling of invalid inputs and division by zero.

**Independent Test**: Running test_calculator.py should pass all test cases for basic arithmetic, and manually interacting with the Streamlit application should yield correct results for all operations and handle edge cases as defined in the spec.
Can be fully tested by providing various numeric inputs and selecting arithmetic operators (valid, invalid, division by zero) and verifying the output through the web application.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- T003 [US1] Run unit tests in test_calculator.py to confirm all basic arithmetic functions and number parsing work correctly.
- T004 [US1] Manually test addition via Streamlit app (e.g., 1st number: 10, 2nd number: 5, operator: +)
- T005 [US1] Manually test subtraction via Streamlit app (e.g., 1st number: 10, 2nd number: 5, operator: -)
- T006 [US1] Manually test multiplication via Streamlit app (e.g., 1st number: 10, 2nd number: 5, operator: *)
- T007 [US1] Manually test division (including by zero error handling) via Streamlit app (e.g., 1st number: 10, 2nd number: 0, operator: /)
- T008 [US1] Manually test invalid numeric input handling via Streamlit app (e.g., 1st number: a, 2nd number: 5, operator: +)


---

## Phase 4: User Story 2 - Perform Exponentiation and Percentage (Priority: P2)

**Goal**: Users can input two numbers and select an operator for exponentiation or percentage to receive the calculated result.

**Independent Test**: Running test_calculator.py should pass all test cases for exponentiation and percentage, and manually interacting with the Streamlit application should yield correct results for these operations and handle edge cases as defined in the spec.

### Tests for User Story 2 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- T009 [US2] Run unit tests in test_calculator.py to confirm exponentiation and percentage functions work correctly.
- T010 [US2] Manually test exponentiation via Streamlit app (e.g., 1st number: 2, 2nd number: 3, operator: **)
- T011 [US2] Manually test percentage via Streamlit app (e.g., 1st number: 50, 2nd number: 100, operator: %)
- T012 [US2] Manually test invalid operations for percentage (e.g., 1st number: 50, 2nd number: a, operator: %)


## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User Story 1 can proceed
  - User Story 2 can proceed after User Story 1 completion.

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Setup (Phase 1) - No dependencies on other stories
- **User Story 2 (P2)**: Depends on User Story 1 completion for core functionality and UI structure.

### Within Each User Story

- Verification tasks should be executed in a logical order to ensure comprehensive testing.

### Parallel Opportunities

- All Setup tasks (T001, T002) can be considered parallel as they involve checking file existence.
- Within User Story 1, manual testing tasks (T004-T008) can be performed in any order once the unit tests (T003) have passed.
- Within User Story 2, manual testing tasks (T010-T012) can be performed in any order once the unit tests (T009) have passed.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 3: User Story 1
3. **STOP and VALIDATE**: Test User Story 1 independently
4. Complete Phase 4: User Story 2
5. **STOP and VALIDATE**: Test User Story 2 independently
6. Deploy/demo if ready

## Notes

- Each user story should be independently completable and testable
- Verify tests fail before implementing