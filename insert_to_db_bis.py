from pg_db_conn_manager import DBConnection
from io import TextIOBase
from pathlib import Path

from dotenv import load_dotenv
from pg_db_conn_manager import connect, FormatCopyVal, CopyDir

from utils.export import _open

load_dotenv()
BUFF_SIZE = 65536

SQL_BASE = Path("data/export")

def _insert_from_cp(cp, f:TextIOBase) -> None:
    while True:
        chunk = f.read(BUFF_SIZE)
        if not chunk:
            break
        cp.write(chunk)

def insert_villes(conn: DBConnection) -> None:
    conn.execute("create temp table villes_temp as (select * from villes limit 0);")
    _tables_to_csv(conn, "villes_temp", "villes")
    conn.execute("insert into villes (id_commune, nom_ville, code_postal, ancien_code_commune, ancien_nom, code_departement) select distinct(id_commune), nom_ville, code_postal, ancien_code_commune, ancien_nom, code_departement from villes_temp;")

def insert_parcelles(conn: DBConnection) -> None:
    conn.execute("create temp table parcelles_temps as (select * from parcelles limit 0);")
    _tables_to_csv(conn, "parcelles_temps", "parcelles")
    conn.execute("insert into parcelles (id_parcelle, ancien_id_parcelle, id_adresse) select distinct on (id_parcelle) id_parcelle, ancien_id_parcelle, id_adresse from parcelles_temps;")


def insert_biens(conn: DBConnection) -> None:
    conn.execute("create temp table biens_temp as (select * from bien limit 0);")
    _tables_to_csv(conn, "biens_temp", "biens")
    conn.execute("""insert into bien (id_bien, surface_reelle_bati,
    nombre_pieces_principale,
    numero_volume,
    lot1,
    lot1_surface_carrez,
    lot2,
    lot2_surface_carrez,
    lot3,
    lot3_surface_carrez,
    lot4,
    lot4_surface_carrez,
    lot5,
    surface_terrain,
    nombre_lots,
    lot5_surface_carrez,
    id_parcelle,
    code_nature,
    code_nature_special,
    type_local) select distinct on (id_bien) id_bien, surface_reelle_bati,
nombre_pieces_principale,
numero_volume,
lot1,
lot1_surface_carrez,
lot2,
lot2_surface_carrez,
lot3,
lot3_surface_carrez,
lot4,
lot4_surface_carrez,
lot5,
surface_terrain,
nombre_lots,
lot5_surface_carrez,
id_parcelle,
code_nature,
code_nature_special,
type_local from biens_temp;""")





def _tables_to_csv(conn, table: str, name: str) -> None:
    with (_open(SQL_BASE / f"{name}.csv", "r") as f,
        conn.copy(CopyDir.FROMSTDIN, table, copy_format = FormatCopyVal.CSV) as cp
        ) :
           _insert_from_cp(cp, f)

def main() -> None:
    with connect(None) as conn:
        print("villes")
        insert_villes(conn)

        print("types_local")
        _tables_to_csv(conn, table = "types_local", name = "types_local")

        print("natures")
        _tables_to_csv(conn, table = "natures", name = "natures")

        print("natures_spe")
        _tables_to_csv(conn, table = "natures_spe", name = "natures_spe")

        print("adresses")
        _tables_to_csv(conn, table = "adresses", name = "adresses")

        print("parcelles")
        insert_parcelles(conn)

        print("biens")
        insert_biens(conn)

        print("mutations")
        _tables_to_csv(conn, table = "mutations", name = "mutations")

        print("transferts")
        _tables_to_csv(conn, table = "transferts", name = "transferts")

        



if __name__ == '__main__':
    main()