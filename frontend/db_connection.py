
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text


# Find the project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load environment variables from the project root
load_dotenv(PROJECT_ROOT / ".env")


def get_db_engine():
    """
    Create and return a SQLAlchemy MySQL engine.
    """

    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "3306")
    database = os.getenv("DB_NAME")
    username = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")

    if not all([database, username, password]):
        raise ValueError(
            "Database configuration is missing. "
            "Please check your project's .env file."
        )

    # Create MySQL connection URL safely
    connection_url = URL.create(
        drivername="mysql+pymysql",
        username=username,
        password=password,
        host=host,
        port=int(port),
        database=database
    )

    # Create SQLAlchemy engine
    engine = create_engine(connection_url)

    return engine


def test_connection():
    """
    Test the MySQL database connection.
    """

    engine = get_db_engine()

    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return True
