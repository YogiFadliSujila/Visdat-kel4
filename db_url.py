def normalize_db_url(url: str) -> str:
    """Paksa driver psycopg2 yang memang terpasang di requirements.

    SQLAlchemy 2.1 memilih psycopg (v3) untuk skema `postgresql://`, padahal
    proyek ini memakai psycopg2-binary. Connection string dari dashboard
    Supabase juga memakai skema tanpa driver, jadi diseragamkan di sini.
    """
    url = url.strip()
    for prefix in ("postgres://", "postgresql://"):
        if url.startswith(prefix):
            return "postgresql+psycopg2://" + url[len(prefix):]
    return url
