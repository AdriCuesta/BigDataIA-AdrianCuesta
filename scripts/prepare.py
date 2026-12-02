import os
from tempfile import TemporaryDirectory

import duckdb

from download import DATA, PARQUET, has_expected_hash

DATABASE = DATA / "analysis.duckdb"


def main():
    if not has_expected_hash(PARQUET):
        raise SystemExit("Ejecuta primero uv run --locked scripts/download.py.")

    with TemporaryDirectory(dir=DATA) as directory:
        temporary_db = os.path.join(directory, DATABASE.name)
        with duckdb.connect(temporary_db) as connection:
            connection.execute(
                r"""
                CREATE TABLE review_lengths AS
                SELECT
                    label,
                    text IS NULL AS is_null_text,
                    LEN(REGEXP_EXTRACT_ALL(text, '[^\x09-\x0D\x20]+')) AS word_count,
                    LENGTH(text) AS character_count
                FROM READ_PARQUET(?)
                """,
                [str(PARQUET)],
            )
        os.replace(temporary_db, DATABASE)
    print("Base de análisis preparada.")


if __name__ == "__main__":
    main()
