from pathlib import Path

from pg_db_conn_manager import connect

def load_sql(path: Path) -> str:
    with path.open() as f:
        return f.read()


def create_database():
    with connect(None) as conn:
        conn.execute("drop schema if exists public cascade;")
        conn.execute("create schema public;")
        conn.execute(load_sql(Path("sql/tables/mutations.sql")))
        conn.execute(load_sql(Path("sql/tables/villes.sql")))
        conn.execute(load_sql(Path("sql/tables/adresses.sql")))
        conn.execute(load_sql(Path("sql/tables/natures.sql")))
        conn.execute(load_sql(Path("sql/tables/natures_spe.sql")))
        conn.execute(load_sql(Path("sql/tables/parcelles.sql")))
        conn.execute(load_sql(Path("sql/tables/transferts.sql")))
        conn.execute(load_sql(Path("sql/tables/types_local.sql")))
        conn.execute(load_sql(Path("sql/tables/biens.sql")))
    