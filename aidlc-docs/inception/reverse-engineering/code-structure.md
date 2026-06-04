# Code Structure

## Build System
- **Type**: None detected.
- **Configuration**: No `pyproject.toml`, `requirements.txt`, or similar dependency manifest detected.

## Existing Files Inventory
- `app.py` - FastAPI application, Pydantic models, JSON persistence helpers, and route handlers.
- `READme.md` - POC-level instructions for installing AI-DLC rules and running the sample app.
- `setup.sh` - Setup script for AI-DLC rule installation.
- `report.md` - POC report documentation.
- `AGENTS.md` - AI-DLC workflow instructions for Codex.

## Key Modules and Functions
### `TodoIn`
- **Type**: Pydantic request model.
- **Purpose**: Accepts a to-do title for create requests.
- **Current Validation**: Only type validation for `title: str`.

### `Todo`
- **Type**: Pydantic response model.
- **Purpose**: Represents persisted to-do items with `id`, `title`, and `done`.

### `_load()`
- **Purpose**: Reads the JSON file and returns persisted records.
- **Current Behavior**: Returns an empty list when the file does not exist.

### `_save(items)`
- **Purpose**: Writes the complete to-do list to the JSON file.

### Route Handlers
- `GET /todos` lists all items.
- `POST /todos` creates one item.
- `POST /todos/{todo_id}/complete` marks one item complete.
- `DELETE /todos/{todo_id}` deletes one item.

## Design Patterns
### Thin Controller
- **Location**: Route handlers in `app.py`.
- **Purpose**: Keeps all API behavior in a small set of route functions.
- **Implementation**: Route handlers call local persistence helpers directly.

## Critical Dependencies
### FastAPI
- **Version**: Not pinned in repository.
- **Usage**: Web framework and route declaration.
- **Purpose**: HTTP API implementation.

### Pydantic
- **Version**: Not pinned in repository.
- **Usage**: Request and response models.
- **Purpose**: Data validation and serialization.
