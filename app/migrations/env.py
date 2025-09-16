import os
from logging.config import fileConfig
from alembic import context
from sqlalchemy import engine_from_config, pool
from app.database import Base  # Your Base from SQLAlchemy models

config = context.config

# this line will read the .ini file if present
fileConfig(config.config_file_name)

# set the SQLAlchemy URL dynamically from env var
config.set_main_option('sqlalchemy.url', os.getenv('DATABASE_URL'))

target_metadata = Base.metadata

def run_migrations_offline():
    # ...

def run_migrations_online():
    # ...

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
