## ADDED Requirements

### Requirement: Todo color codes

The system SHALL store a `color_code` on every todo item and SHALL include it in every todo response. When a todo is created without a `color_code`, the system SHALL use `#3b82f6`. A supplied `color_code` SHALL be a 3- or 6-digit hexadecimal color prefixed with `#`; surrounding whitespace SHALL be trimmed. A todo request with any other `color_code` value SHALL be rejected with `422 Unprocessable Entity`. `POST`, `PUT`, and `PATCH /todos` SHALL accept `color_code`, and a `PUT` or `PATCH` that omits it SHALL preserve the todo's existing color.

#### Scenario: Default color on creation
- **WHEN** a `POST /todos` request is made with body `{"title": "Buy milk"}`
- **THEN** the response has status `201 Created` and `color_code` is `#3b82f6`

#### Scenario: Custom color on creation
- **WHEN** a `POST /todos` request is made with body `{"title": "Buy milk", "color_code": "  #FF0066  "}`
- **THEN** the response has status `201 Created`, `color_code` is `#FF0066`, and subsequent reads return the same value

#### Scenario: Short hex color
- **WHEN** a `POST /todos` request is made with body `{"title": "Buy milk", "color_code": "#0a5"}`
- **THEN** the response has status `201 Created` and `color_code` is `#0a5`

#### Scenario: Invalid color
- **WHEN** a todo request is made with `color_code` set to `red`, `123456`, or `#gggggg`
- **THEN** the system responds with `422 Unprocessable Entity` and no todo is created or changed

#### Scenario: Color-only update
- **WHEN** a `PATCH /todos/{id}` request is made with body `{"color_code": "#00ff00"}` for an existing todo
- **THEN** the response has status `200 OK`, `color_code` is `#00ff00`, and `title` and `completed` are unchanged

#### Scenario: Update without a color
- **WHEN** a `PUT /todos/{id}` request is made without `color_code` for a todo that has `color_code` `#ff0066`
- **THEN** the response has status `200 OK` and `color_code` remains `#ff0066`
