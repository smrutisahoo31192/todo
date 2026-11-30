from pathlib import Path

from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine, inspect, text

from app.colors import DEFAULT_COLOR_CODE


def test_color_code_migration_upgrades_and_downgrades(tmp_path: Path) -> None:
    db_url = f"sqlite:///{tmp_path / 'migration.db'}"
    config = Config(str(Path(__file__).resolve().parents[1] / "alembic.ini"))
    config.set_main_option("sqlalchemy.url", db_url)

    command.upgrade(config, "154662f78598")
    engine = create_engine(db_url)
    with engine.begin() as connection:
        connection.execute(
            text("INSERT INTO todos (title, completed) VALUES ('legacy', 0)")
        )

    command.upgrade(config, "head")
    with engine.connect() as connection:
        columns = [column["name"] for column in inspect(connection).get_columns("todos")]
        assert "color_code" in columns
        assert (
            connection.execute(text("SELECT color_code FROM todos")).scalar_one()
            == DEFAULT_COLOR_CODE
        )

    command.downgrade(config, "154662f78598")
    with engine.connect() as connection:
        columns = [column["name"] for column in inspect(connection).get_columns("todos")]
        assert "color_code" not in columns

    engine.dispose()
