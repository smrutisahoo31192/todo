from sqlalchemy.orm import Session

from app.colors import DEFAULT_COLOR_CODE
from app.models import Todo


def _serialize(todo: Todo) -> dict:
    """Convert a todo record into the API response shape."""
    return {
        "id": todo.id,
        "title": todo.title,
        "completed": todo.completed,
        "color_code": todo.color_code,
    }


def get_all(session: Session) -> list[dict]:
    """Get all todos."""
    todos = session.query(Todo).all()
    return [_serialize(todo) for todo in todos]


def get_by_id(session: Session, todo_id: int) -> dict | None:
    """Get a todo by ID."""
    todo = session.query(Todo).filter_by(id=todo_id).first()
    if todo is None:
        return None
    return _serialize(todo)


def create(session: Session, title: str, color_code: str = DEFAULT_COLOR_CODE) -> dict:
    """Create a new todo."""
    todo = Todo(title=title, completed=False, color_code=color_code)
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return _serialize(todo)


def update(
    session: Session,
    todo_id: int,
    title: str,
    completed: bool,
    color_code: str | None = None,
) -> dict | None:
    """Update a todo (full update)."""
    todo = session.query(Todo).filter_by(id=todo_id).first()
    if todo is None:
        return None
    todo.title = title
    todo.completed = completed
    if color_code is not None:
        todo.color_code = color_code
    session.commit()
    session.refresh(todo)
    return _serialize(todo)


def patch(session: Session, todo_id: int, **fields) -> dict | None:
    """Partial update a todo."""
    todo = session.query(Todo).filter_by(id=todo_id).first()
    if todo is None:
        return None
    for key, value in fields.items():
        if value is not None:
            setattr(todo, key, value)
    session.commit()
    session.refresh(todo)
    return _serialize(todo)


def delete(session: Session, todo_id: int) -> bool:
    """Delete a todo by ID."""
    todo = session.query(Todo).filter_by(id=todo_id).first()
    if todo is None:
        return False
    session.delete(todo)
    session.commit()
    return True


def reset(session: Session) -> None:
    """Clear all todos (used in tests)."""
    session.query(Todo).delete()
    session.commit()
