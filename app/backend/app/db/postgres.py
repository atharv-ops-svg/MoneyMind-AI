
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker

from app.core.config import get_settings


settings = get_settings()

is_local_database = settings.postgres_host.lower() in {
    "localhost",
    "127.0.0.1",
    "::1",
}

# Your Neon endpoint ID.
NEON_ENDPOINT_ID = "ep-little-dawn-bimibgza"

# Neon requires the endpoint option for clients that do not send SNI.
connection_query = {}

if not is_local_database:
    connection_query["options"] = f"endpoint={NEON_ENDPOINT_ID}"

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=settings.postgres_user,
    password=settings.postgres_password.get_secret_value(),
    host=settings.postgres_host,
    port=settings.postgres_port,
    database=settings.postgres_db,
    query=connection_query,
)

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
