from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool

from alembic import context

# App imports: the database URL and the model metadata.
from app.config import settings
from app.db import Base

# Import every module that defines tables, so Base.metadata is complete.
from app.simulator import tables  # noqa: F401
from app.ai import knowledge_table  # noqa: F401

config = context.config

# Point Alembic at the app's database URL instead of a hardcoded one.
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL or "")

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# This is what "alembic revision --autogenerate" compares against.
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )
        with context.begin_transaction():
            context.run_migrations()


if context.config.config_file_name is not None:
    pass

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
