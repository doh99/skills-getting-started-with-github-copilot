# Project instructions

## Repository

- This repository contains a small FastAPI application in `src/app.py`.
- The API manages in-memory extracurricular activities and student signups.
- Static frontend assets live in `src/static/`.
- Keep changes focused on the requested behavior; do not modify exercise workflow files under `.github/workflows/` or exercise steps under `.github/steps/` unless explicitly requested.

## Python conventions

- Use Python 3.13-compatible syntax and the existing FastAPI style.
- Prefer small functions with clear names and explicit return values.
- Keep imports at the top of the file and remove unused imports.
- Preserve the existing in-memory `activities` data model unless the task explicitly requires a schema change.
- Preserve existing API paths and response shapes unless the task explicitly changes the contract.
- Raise `HTTPException` for API errors and keep status codes and error details consistent with the existing endpoint behavior.

## Tests

- Use `pytest` and `httpx` for backend tests.
- Put tests in a top-level `tests/` directory.
- Use `TestClient` to exercise the FastAPI app from `src.app`.
- Structure tests with Arrange-Act-Assert comments or clearly separated setup, request, and assertions.
- Isolate mutable state between tests. Restore or copy `src.app.activities` when a test changes it.
- Cover the happy path and relevant error cases, including unknown activities and duplicate signups if the behavior is part of the request.
- Run the smallest relevant test first, then run the full suite:
  - `python -m pytest tests/test_<module>.py`
  - `python -m pytest`

## Validation and change safety

- Inspect existing code and tests before changing behavior.
- Add or update tests for behavior changes.
- Do not invent dependencies; use only packages already declared in `requirements.txt` unless the task requires a dependency change.
- Do not commit credentials, tokens, PATs, or populated authorization headers.
- Do not claim a test passed unless it was run and its output was reviewed.
- Keep documentation synchronized when public API behavior or setup commands change.