from pathlib import Path
import shutil
import logging

from airflow import DAG
from airflow.sdk import task, task_group, Variable
from airflow.utils.trigger_rule import TriggerRule

logger = logging.getLogger(__name__)

BUFFER_SIZE = 60964

DATA_PATH = Path("/opt/airflow/data_exp/")
DATA_PATH.mkdir(exist_ok=True, parents=True)


TABLES = [
    "adresse",
    "mutation",
    "calendrier",
    "nature",
    "nature_spe",
    "parcelle",
    "type_local",
    "fait_dvf",
]

with DAG(
    dag_id="dvf_rel_to_dec",
    dag_display_name="DVF relationnel vers décisionnel",
    tags=["SAE", "univ", "DVF"],
    description="Importe les données depuis le modèle REL vers le modèle DEC",
) as dag:

    @task_group(group_id="import_data")
    def fetch_data():
        @task
        def fetch_table(table: str) -> None:
            import csv
            from pg_db_conn_manager import (
                connect,
                CopyDir,
                FormatCopyVal,
                OptionsCopy,
            )

            conn_info = {
                "host": Variable.get("PGHOST"),
                "port": Variable.get("PGPORT"),
                "password": Variable.get("PGPASSWORD"),
                "sslmode": Variable.get("PGSSLMODE"),
                "user": Variable.get("PGUSER"),
                "database": Variable.get("PGDATABASE"),
            }
            with connect(conn_info) as conn:
                file = DATA_PATH / f"{table}.csv"
                options = OptionsCopy(
                    header=False, quote='"', delimiter=",", encoding="utf-8"
                )
                with (
                    conn.copy(
                        CopyDir.TOSTDIN,
                        target=f"select * from {table}",
                        copy_format=FormatCopyVal.CSV,
                        options=options,
                    ) as cp,
                    file.open("w", encoding="utf-8", newline="") as f,
                ):
                    text_stream = (chunk.tobytes().decode("utf-8") for chunk in cp)
                    reader = csv.DictReader(text_stream, delimiter=",", quotechar='"')
                    writer = csv.DictWriter(
                        f,
                        delimiter=",",
                        quotechar='"',
                        fieldnames=list(reader.fieldnames),
                    )

                    for row in reader:
                        writer.writerow(row)

        for table_name in TABLES:
            fetch_table.override(task_id=f"fetch_{table_name}")(table_name)

    def insert_into_dec(conn, table: str):
        import csv

        from pg_db_conn_manager import CopyDir, FormatCopyVal, OptionsCopy, DBConnection

        options = OptionsCopy(delimiter=",", quote='"', encoding="utf-8", header=False)
        conn: DBConnection

        file = DATA_PATH / f"{table}.csv"

        with (
            conn.copy(
                CopyDir.FROMSTDIN, table, copy_format=FormatCopyVal.CSV, options=options
            ) as cp,
            file.open(encoding="utf-8", newline="") as f,
        ):
            while True:
                chunk = f.read(BUFFER_SIZE)

                if not chunk:
                    break
                cp.write(chunk)

    @task
    def insert_all_into_dec():
        from pg_db_conn_manager import connect

        conn_info = {
            "host": Variable.get("PGHOST"),
            "port": Variable.get("PGPORT"),
            "password": Variable.get("PGPASSWORD"),
            "sslmode": Variable.get("PGSSLMODE"),
            "user": Variable.get("PGUSER"),
            "database": Variable.get("PGDATABASEDEC"),
        }

        with connect(conn_info) as conn:
            conn.execute("SET CONSTRAINTS ALL DEFERRED;")
            for table in TABLES:
                logger.info("Insertion de la table %s", table)
                insert_into_dec(conn, table)
                conn.commit()

     @task(trigger_rule=TriggerRule.ALL_DONE)
     def clean_temp_files():
        shutil.rmtree(DATA_PATH, ignore_errors=True)

    fetch_data() >> insert_all_into_dec()  >> clean_temp_files()
