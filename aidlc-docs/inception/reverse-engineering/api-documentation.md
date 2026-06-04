# API Documentation

## REST APIs
### List To-Dos
- **Method**: GET
- **Path**: `/todos`
- **Purpose**: Return every persisted to-do item.
- **Request**: No body.
- **Response**: List of `Todo` objects.

### Create To-Do
- **Method**: POST
- **Path**: `/todos`
- **Purpose**: Create a new incomplete to-do item.
- **Request**: JSON body matching `TodoIn`.
- **Response**: Created `Todo` object with generated `id`.
- **Status**: 201 Created.

### Complete To-Do
- **Method**: POST
- **Path**: `/todos/{todo_id}/complete`
- **Purpose**: Mark an existing to-do item as complete.
- **Request**: `todo_id` path parameter.
- **Response**: Updated `Todo` object.
- **Errors**: 404 when no matching item exists.

### Delete To-Do
- **Method**: DELETE
- **Path**: `/todos/{todo_id}`
- **Purpose**: Delete an existing to-do item.
- **Request**: `todo_id` path parameter.
- **Response**: Empty body.
- **Status**: 204 No Content.
- **Errors**: 404 when no matching item exists.

## Data Models
### TodoIn
- **Fields**:
  - `title: str` - title submitted by the client.
- **Validation**: Type validation only; no length, blank-string, or whitespace normalization rules currently exist.

### Todo
- **Fields**:
  - `id: str` - generated hexadecimal UUID string.
  - `title: str` - to-do title.
  - `done: bool` - completion state, default `False`.
- **Relationships**: None.
- **Validation**: Response-model validation through FastAPI.
