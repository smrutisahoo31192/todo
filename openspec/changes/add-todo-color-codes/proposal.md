## Why

Todo items currently expose only `id`, `title`, and `completed`, so clients cannot attach a color for visual grouping or status cues. Users need a validated, persistent color code on each todo.

## What Changes

- Add a `color_code` column to the `todos` table with a default of `#3b82f6`.
- Accept an optional `color_code` on `POST`, `PUT`, and `PATCH /todos`, validate it as a 3- or 6-digit hex color, and trim surrounding whitespace.
- Return `color_code` in every todo response.
- Add an Alembic migration so existing databases gain the new column.

## Capabilities

### New Capabilities

- `todo-color-codes`: validated hex color codes stored on todo items and exposed through the todo REST API.

### Modified Capabilities

*(none — the existing `todo-crud` request/response contract gains one optional field without changing its endpoints)*

## Impact

- **Code**: `app/colors.py`, `app/models.py`, `app/schemas.py`, `app/storage.py`, `app/routers/todos.py`, and a new Alembic revision
- **APIs**: Todo responses now include `color_code`; create/update requests may include it
- **Dependencies**: No new runtime dependencies
- **Tests**: New color-code cases in `tests/test_todos.py` and `tests/test_storage.py`
