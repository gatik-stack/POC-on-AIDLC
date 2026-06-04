# System Architecture

## System Overview
The system is a single-process FastAPI application. It exposes HTTP endpoints and persists all to-do records to a local `todos.json` file beside `app.py`.

## Components
### FastAPI Application
- **Location**: `app.py`
- **Purpose**: HTTP API surface for to-do operations.
- **Responsibilities**: Route registration, request parsing, response serialization, and HTTP errors.
- **Dependencies**: FastAPI, Pydantic, standard library JSON and filesystem APIs.
- **Type**: Application

### JSON File Store
- **Location**: `todos.json` at runtime
- **Purpose**: Local persistence for to-do items.
- **Responsibilities**: Stores serialized list of dictionaries.
- **Dependencies**: Filesystem availability.
- **Type**: Data store

## Data Flow
1. Client sends an HTTP request to a FastAPI route.
2. FastAPI validates request shape using Pydantic models where applicable.
3. Route handlers call `_load()` to read `todos.json` when needed.
4. Mutating route handlers update the in-memory list and call `_save()`.
5. FastAPI serializes the returned dictionary or list using response models.

## Integration Points
- **External APIs**: None.
- **Databases**: Local JSON file only.
- **Third-party Services**: None.

## Infrastructure Components
- **Deployment Model**: Local ASGI app run with Uvicorn.
- **Networking**: Local HTTP server managed by Uvicorn.
