from sqlalchemy.orm import Session

from app.models import Todo


def _to_dict(todo: Todo) -> dict:
    """Convert a Todo instance to a response dictionary."""
    return {
        "id": todo.id,
        "title": todo.title,
        "completed": todo.completed,
        "labels": todo.labels,
    }


def get_all(session: Session) -> list[dict]:
    """Get all todos."""
    todos = session.query(Todo).all()
    return [_to_dict(todo) for todo in todos]


def get_by_id(session: Session, todo_id: int) -> dict | None:
    """Get a todo by ID."""
    todo = session.query(Todo).filter_by(id=todo_id).first()
    if todo is None:
        return None
    return _to_dict(todo)


def create(session: Session, title: str, labels: list[str] | None = None) -> dict:
    """Create a new todo."""
    todo = Todo(title=title, completed=False, labels=labels or [])
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return _to_dict(todo)


def update(
    session: Session,
    todo_id: int,
    title: str,
    completed: bool,
    labels: list[str] | None = None,
) -> dict | None:
    """Update a todo (full update)."""
    todo = session.query(Todo).filter_by(id=todo_id).first()
    if todo is None:
        return None
    todo.title = title
    todo.completed = completed
    if labels is not None:
        todo.labels = labels
    session.commit()
    session.refresh(todo)
    return _to_dict(todo)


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
    return _to_dict(todo)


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
