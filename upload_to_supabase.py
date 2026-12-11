import os
import tomllib
from pathlib import Path

from sqlalchemy import create_engine, text

from data_prep import load_and_clean_shipments
from db_url import normalize_db_url

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "Sample - Superstore.csv"
SCHEMA_PATH = BASE_DIR / "schema.sql"
SECRETS_PATH = BASE_DIR / ".streamlit" / "secrets.toml"


def get_database_url() -> str:
    """Prioritas: environment variable, lalu .streamlit/secrets.toml."""
    url = os.environ.get("SUPABASE_DB_URL", "").strip()
    if url:
        return url

    if SECRETS_PATH.exists():
        with SECRETS_PATH.open("rb") as fh:
            url = str(tomllib.load(fh).get("SUPABASE_DB_URL", "")).strip()

    return url


def split_sql_statements(sql: str) -> list[str]:
    """Pecah file SQL sederhana per titik koma (schema.sql tidak memakai function/trigger)."""
    lines = [line for line in sql.splitlines() if not line.strip().startswith("--")]
    return [stmt.strip() for stmt in "\n".join(lines).split(";") if stmt.strip()]


def main() -> None:
    database_url = get_database_url()
    if not database_url:
        raise ValueError(
            "SUPABASE_DB_URL belum diatur. Isi .streamlit/secrets.toml "
            "atau set environment variable SUPABASE_DB_URL."
        )

    clean_df = load_and_clean_shipments(CSV_PATH)

    engine = create_engine(normalize_db_url(database_url))
    with engine.begin() as conn:
        for statement in split_sql_statements(SCHEMA_PATH.read_text(encoding="utf-8")):
            conn.execute(text(statement))

        conn.execute(text("TRUNCATE TABLE public.logistics_shipments;"))
        clean_df.to_sql(
            "logistics_shipments",
            con=conn,
            schema="public",
            if_exists="append",
            index=False,
            chunksize=500,
            method="multi",
        )

        total_rows = conn.execute(
            text("SELECT COUNT(*) FROM public.logistics_shipments;")
        ).scalar_one()

    print(f"Berhasil mengunggah {len(clean_df):,} baris ke Supabase.")
    print(f"Verifikasi: tabel public.logistics_shipments berisi {total_rows:,} baris.")


if __name__ == "__main__":
    main()
