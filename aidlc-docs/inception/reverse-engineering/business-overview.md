# Business Overview

## Business Description
- **Business Description**: The system implements a minimal To-Do REST API for creating, listing, completing, and deleting tasks.
- **Business Transactions**:
  - Create a to-do item with a title.
  - List all persisted to-do items.
  - Mark an existing to-do item as complete.
  - Delete an existing to-do item.
- **Business Dictionary**:
  - **To-Do**: A task record containing an identifier, title, and completion status.
  - **Done**: Boolean completion state for a to-do item.

## Component Level Business Descriptions
### app.py
- **Purpose**: Exposes the To-Do API and stores data in a local JSON file.
- **Responsibilities**: Request handling, response modeling, persistence helpers, and error handling for missing items.
