
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker

from app.core.config import get_settings


settings = get_settings()

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=settings.postgres_user,
    password=settings.postgres_password.get_secret_value(),
    host=settings.postgres_host,
    port=settings.postgres_port,
    database=settings.postgres_db,
)

# Require SSL for remote PostgreSQL databases, such as Neon.
# Local PostgreSQL connections do not require SSL.
is_local_database = settings.postgres_host.lower() in {
    "localhost",
    "127.0.0.1",
    "::1",
}

postgres_engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args={
        "sslmode": "disable" if is_local_database else "require",
    },
)

PostgresSessionLocal = sessionmaker(
    bind=postgres_engine,
    autoflush=False,
    expire_on_commit=False,
)
