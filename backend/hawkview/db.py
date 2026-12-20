import os

import psycopg
from dotenv import load_dotenv

from hawkview.check import CheckResult

load_dotenv()


def save(result: CheckResult) -> None:
    """Store one check in the database."""
    with psycopg.connect(
        host="localhost",
        dbname="hawkview",
        user="hawkview",
        password=os.environ["POSTGRES_PASSWORD"],
    ) as conn:
        conn.execute(
            "INSERT INTO checks (url, is_up, response_ms, status_code, error) VALUES (%s, %s, %s, %s, %s)",
            (result.url, result.is_up, result.response_ms, result.status_code, result.error),
        )