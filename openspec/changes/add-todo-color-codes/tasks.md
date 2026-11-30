## 1. Color code rules

- [x] 1.1 Add `app/colors.py` with `DEFAULT_COLOR_CODE` and validation for 3- or 6-digit hex codes with whitespace trimming

## 2. Persistence

- [x] 2.1 Add the `color_code` column to `app/models.py` with an ORM and server default
- [x] 2.2 Add an Alembic revision that adds the column to existing databases and removes it on downgrade

## 3. API contract

- [x] 3.1 Add optional `color_code` to `TodoCreate`, `TodoUpdate`, and `TodoPatch`, and required `color_code` to `TodoResponse`
- [x] 3.2 Serialize `color_code` in all storage responses and pass it through the todo router

## 4. Tests and documentation

- [x] 4.1 Cover defaults, valid colors, invalid colors, and color-only updates in the backend tests
- [x] 4.2 Add the `Todo` shape with `color_code` to the frontend API client
- [x] 4.3 Document the field and the migration step in `README.md`
