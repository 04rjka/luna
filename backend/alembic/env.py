from logging.config import fileConfig
from alembic import context
from sqlalchemy import create_engine

from app.config import settings
from app.db.db import Base
import app.models  # must import ALL models so Base.metadata knows them

if context.config.config_file_name:
    fileConfig(context.config.config_file_name)

target_metadata = Base.metadata
URL = settings.database_url


def run_migrations_offline():
    context.configure(url=URL, target_metadata=target_metadata,
                      literal_binds=True, compare_type=True)
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    engine = create_engine(URL)
    with engine.connect() as conn:
        context.configure(connection=conn, target_metadata=target_metadata,
                          compare_type=True)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()