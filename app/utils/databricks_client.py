import os
from pathlib import Path

from dotenv import load_dotenv
from databricks import sql

# Load credentials from project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]

load_dotenv(PROJECT_ROOT / ".env", override=True)


def get_databricks_connection():

    host = os.getenv("DATABRICKS_SERVER_HOSTNAME")
    http_path = os.getenv("DATABRICKS_HTTP_PATH")
    token = os.getenv("DATABRICKS_TOKEN")

    if not all([host, http_path, token]):
        raise ValueError(
            "Databricks credentials are missing."
        )

    return sql.connect(
        server_hostname=host,
        http_path=http_path,
        access_token=token
    )


def execute_query(query, parameters=None):

    with get_databricks_connection() as connection:

        with connection.cursor() as cursor:

            cursor.execute(query, parameters or ())
            return cursor.fetchall()