---
name: generate-tests
description: Generate focused pytest tests for FastAPI behavior in this repository. Use when adding or updating tests for src/app.py or API changes.
---

# Generate tests

## Goal

Create focused tests that verify observable behavior without changing production code unless the request explicitly asks for it.

## Workflow

1. Read `src/app.py`, `pytest.ini`, `requirements.txt`, and existing tests.
2. Identify the behavior to test and the relevant endpoint, function, or state transition.
3. Decide the smallest test cases that cover:
   - The happy path.
   - Important error cases.
   - State changes and isolation requirements.
   - Any explicitly requested edge cases.
4. Put tests in `tests/` and name files `test_<topic>.py`.
5. Import the app with `from src.app import app` and use `fastapi.testclient.TestClient`.
6. Structure each test with Arrange-Act-Assert. Use comments only when they clarify the three phases.
7. Preserve and restore mutable state when a test mutates `src.app.activities`.
8. Use concrete status codes and response bodies rather than broad assertions.
9. Run:
   - `python -m pytest tests/test_<topic>.py`
   - `python -m pytest`
10. Report which tests passed, failed, or could not run. Do not claim success without command output.

## Repository-specific expectations

- Keep API paths exactly as implemented unless the task changes the contract.
- For `/activities`, verify the returned activity data and participant lists.
- For `/activities/{activity_name}/signup`, verify the success response and state change.
- Verify unknown activity names return HTTP 404 with the existing detail message.
- If duplicate signup behavior is part of the task, test the exact intended behavior and keep the test aligned with the production contract.
- Do not add dependencies that are not already present in `requirements.txt`.
