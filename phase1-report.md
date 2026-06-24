# Phase 1 Report: AI-DLC Setup and Inception on a FastAPI To-Do API

**Author:** Ashish  
**Date:** 2026-06-24  
**Project:** AI-DLC x Codex POC  
**Branch:** p-1  

---

## 1. Objective

Set up the AWS Labs AI-DLC (AI-Driven Development Life Cycle) methodology on a minimal FastAPI To-Do REST API and run the workflow through its initial stages using OpenAI Codex, documenting what was generated at each point.

---

## 2. Setup Steps

### 2.1 Project Baseline

The target project is a single-file FastAPI application (`app.py`) implementing four CRUD endpoints for to-do items, persisted to a local `todos.json` file. No tests, no dependency manifest, no linting configuration existed before the workflow began.

### 2.2 AI-DLC Installation

1. **Copied `core-workflow.md` to `./AGENTS.md`** — Codex auto-discovers this file at the project root on session start.
2. **Copied `.aidlc-rule-details/`** alongside it — contains the detailed phase rules (common, inception, construction, operations, extensions) that `AGENTS.md` references on demand.
3. **Created supporting files**: `setup.sh` (automation script), `READme.md` (POC instructions), `report.md` (research report), and `AGENTS.md` (the core workflow).

### 2.3 Trigger

The workflow was kicked off on **2026-06-04** with:

> "Using AI-DLC, add validation and tests to this To-Do API."

---

## 3. What Happened at Each AI-DLC Stage

### 3.1 INCEPTION — Workspace Detection (Completed)

**Status:** Completed  
**Timestamp:** 2026-06-04T08:02:21Z

The AI agent scanned the workspace and determined:

- **Project type:** Brownfield (existing code detected in `app.py`)
- **Reverse engineering needed:** Yes (no prior `aidlc-docs/` artifacts existed)
- **Workspace root:** `C:\Users\ashis\OneDrive\Desktop\aidlc`

This stage ran automatically and produced the initial entries in `aidlc-docs/aidlc-state.md` and `aidlc-docs/audit.md`.

### 3.2 INCEPTION — Reverse Engineering (Completed)

**Status:** Completed  
**Timestamp:** 2026-06-04T08:02:21Z

Because the project was brownfield, the AI analyzed all existing code and generated **8 documentation artifacts** under `aidlc-docs/inception/reverse-engineering/`:

| Artifact | What It Captured |
|---|---|
| `business-overview.md` | Business description (minimal To-Do REST API), four business transactions (create, list, complete, delete), and a business dictionary defining "To-Do" and "Done". |
| `architecture.md` | Single-process FastAPI app overview, JSON file store as the data layer, a 5-step data flow (client request -> validation -> load -> mutate/save -> response), and infrastructure notes (Uvicorn, local HTTP). |
| `code-structure.md` | File inventory (`app.py`, `READme.md`, `setup.sh`, `report.md`, `AGENTS.md`), key modules (`TodoIn`, `Todo`, `_load()`, `_save()`, route handlers), the "Thin Controller" design pattern, and critical unpinned dependencies (FastAPI, Pydantic). |
| `api-documentation.md` | Full REST API spec for all four endpoints (GET/POST/POST/DELETE on `/todos`), request/response shapes, status codes, error conditions, and data model definitions for `TodoIn` and `Todo`. |
| `component-inventory.md` | Single application package (`app.py`); zero infrastructure, shared, or test packages. |
| `technology-stack.md` | Python (unversioned), FastAPI, Pydantic, local filesystem persistence, Uvicorn. Noted: no build tools, no testing tools detected. |
| `dependencies.md` | Internal dependency on `todos.json`; external dependencies on FastAPI, Pydantic, Uvicorn (all unpinned); stdlib dependencies on `json`, `pathlib.Path`, `uuid.uuid4`. |
| `code-quality-assessment.md` | Zero test coverage, no linting configured, five items of technical debt (empty titles accepted, no title length constraint, no tests, unpinned deps, no concurrency protection on the JSON store), and a patterns/anti-patterns summary. |

**Key finding from reverse engineering:** The codebase was functional but had no validation constraints on input, no tests, and no dependency management — exactly the gaps the user's request aimed to address.

### 3.3 INCEPTION — Reverse Engineering Approval Gate (Paused)

**Status:** Reached but not formally approved  
**Timestamp:** 2026-06-04T08:02:21Z

The AI presented the reverse engineering artifacts for review and asked the user to approve continuing to Requirements Analysis. The user responded:

> "I only needed Unit tests for the app.py routes — are the current file routes wrong? What is all this stuff?"

The AI clarified that the existing routes were not wrong and **narrowed the scope to route unit tests only**. The formal AI-DLC flow paused here — Requirements Analysis, Workflow Planning, and subsequent Inception stages were never executed.

### 3.4 INCEPTION — Requirements Analysis (Not Reached)

**Status:** Not executed  
**What would have happened:** The AI would have gathered functional and non-functional requirements, presented extension opt-ins (Security Baseline, Property-Based Testing, Resiliency Baseline), and produced a requirements document. These extensions remain in "Pending" status in `aidlc-state.md`.

### 3.5 INCEPTION — Workflow Planning (Not Reached)

**Status:** Not executed  
**What would have happened:** The AI would have determined which Construction stages to run, set depth levels, and produced a workflow visualization for approval.

### 3.6 CONSTRUCTION — Code Generation (Bypassed the formal flow)

**Status:** Not executed through AI-DLC gates  

Although the formal AI-DLC Construction phase was never entered, **unit tests were generated directly** in `test_app.py` after the user clarified they only wanted route tests. This bypassed the standard AI-DLC gated flow (Functional Design -> NFR Requirements -> Code Generation -> Build and Test).

---

## 4. Artifacts Produced

### 4.1 AI-DLC Documentation (`aidlc-docs/`)

```
aidlc-docs/
├── aidlc-state.md                              # Stage progress tracker
├── audit.md                                    # Timestamped interaction log
└── inception/
    └── reverse-engineering/
        ├── business-overview.md
        ├── architecture.md
        ├── code-structure.md
        ├── api-documentation.md
        ├── component-inventory.md
        ├── technology-stack.md
        ├── dependencies.md
        ├── code-quality-assessment.md
        └── reverse-engineering-timestamp.md
```

### 4.2 Generated Code (`test_app.py`)

Six pytest-based unit tests covering every route in `app.py`:

| Test | Route | What It Verifies |
|---|---|---|
| `test_list_todos_starts_empty` | `GET /todos` | Returns 200 with an empty list when no items exist. |
| `test_create_todo_persists_new_item` | `POST /todos` | Returns 201, generates an `id`, sets `done: false`, and persists the item so a subsequent GET returns it. |
| `test_complete_todo_marks_existing_item_done` | `POST /todos/{id}/complete` | Returns 200 with `done: true` and persists the change. |
| `test_complete_todo_returns_404_for_unknown_id` | `POST /todos/{id}/complete` | Returns 404 with `{"detail": "todo not found"}` for a nonexistent ID. |
| `test_delete_todo_removes_existing_item` | `DELETE /todos/{id}` | Returns 204 with an empty body and removes the item from persistence. |
| `test_delete_todo_returns_404_for_unknown_id` | `DELETE /todos/{id}` | Returns 404 for a nonexistent ID. |

Each test uses a `monkeypatch` fixture to redirect `DB_PATH` to a temporary directory, isolating tests from the real `todos.json`.

---

## 5. What the AI-DLC Flow Completed vs. Skipped

| Stage | Status | Reason |
|---|---|---|
| Workspace Detection | Completed | Always runs; detected brownfield project. |
| Reverse Engineering | Completed | Brownfield with no prior artifacts; generated 8 documents. |
| RE Approval Gate | Reached | User clarified scope; formal approval not given. |
| Requirements Analysis | Not reached | Flow paused at RE approval; user narrowed scope. |
| User Stories | Not reached | Conditional; never evaluated. |
| Workflow Planning | Not reached | Always runs but flow didn't get here. |
| Application Design | Not reached | Conditional; never evaluated. |
| Units Generation | Not reached | Conditional; never evaluated. |
| Construction (all stages) | Not reached | Inception incomplete; tests were generated outside the formal flow. |
| Build and Test | Not reached | Construction never formally entered. |
| Operations | N/A | Placeholder phase; not yet implemented in AI-DLC. |

---

## 6. Observations

1. **The reverse engineering stage produced thorough documentation** — 8 artifacts covering business logic, architecture, API surface, dependencies, and code quality. For a 76-line single-file app, this is comprehensive and would scale well to larger codebases.

2. **The gated flow created friction for a simple task.** The user wanted unit tests; the AI-DLC workflow started with full reverse engineering and was heading toward requirements analysis. The user interrupted to narrow scope. This aligns with the report's own finding that AI-DLC's "heavy bookkeeping" can feel excessive for trivial tasks.

3. **Scope narrowing broke the formal flow.** Once the user said "just give me tests," the AI bypassed the remaining Inception and Construction gates and generated `test_app.py` directly. The tests are correct and well-structured, but they exist outside the AI-DLC audit trail.

4. **Extension opt-ins were never presented.** Security Baseline, Property-Based Testing, and Resiliency Baseline all remain "Pending" in `aidlc-state.md` because Requirements Analysis (where opt-in happens) was never reached.

5. **The audit log captured the scope change.** Despite the flow being interrupted, `audit.md` recorded the user's clarification and the AI's response, preserving traceability.

---

## 7. Recommendations for Phase 2

1. **Resume from Requirements Analysis** if the goal is to complete the full AI-DLC flow — the reverse engineering artifacts are already approved and can be referenced.
2. **Decide on extensions** — Security Baseline would flag the missing input validation on `TodoIn.title`; Property-Based Testing could complement the existing route tests.
3. **Add a dependency manifest** — `requirements.txt` or `pyproject.toml` with pinned versions for FastAPI, Pydantic, Uvicorn, and pytest.
4. **Run the existing tests** to confirm they pass before adding more scope:
   ```bash
   pip install fastapi uvicorn httpx pytest
   pytest test_app.py -v
   ```

---

## Appendix: File Inventory

| File | Purpose |
|---|---|
| `app.py` | FastAPI To-Do API (76 lines, 4 routes, JSON persistence) |
| `test_app.py` | Pytest unit tests for all routes (76 lines, 6 tests) |
| `AGENTS.md` | AI-DLC core workflow rules for Codex |
| `.aidlc-rule-details/` | Detailed phase rules referenced by `AGENTS.md` |
| `aidlc-docs/` | AI-DLC generated documentation (reverse engineering artifacts, state, audit log) |
| `report.md` | Research and POC report on AI-DLC architecture |
| `READme.md` | Project README with setup instructions |
| `setup.sh` | AI-DLC rule installation script |
