# Dependencies

## Internal Dependencies
### `app.py` depends on local `todos.json`
- **Type**: Runtime data dependency.
- **Reason**: Stores to-do records between API calls.

## External Dependencies
### FastAPI
- **Version**: Not pinned.
- **Purpose**: HTTP API routing and request handling.
- **License**: Not declared in repository.

### Pydantic
- **Version**: Not pinned.
- **Purpose**: Data validation and serialization.
- **License**: Not declared in repository.

### Uvicorn
- **Version**: Not pinned.
- **Purpose**: ASGI server for running the app locally.
- **License**: Not declared in repository.

## Standard Library Dependencies
- `json` - JSON serialization and parsing.
- `pathlib.Path` - File path handling.
- `uuid.uuid4` - To-do identifier generation.
