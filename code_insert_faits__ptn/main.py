from pg_db_conn_manager import connect, CopyDir, FormatCopyVal, ConnectionConfig


def main():
    conn_config = ConnectionConfig(
        database="sae_gabin",
        password="cacamullier",
        host="play.dechet.ovh",
        user="gabin_mul",
    )
    conn_dec = conn_config.copy()
    conn_dec["database"] = "gab_star"
    with connect(conn_config) as conn_rel, connect(conn_dec) as conn_dec:
        with (
            conn_rel.copy(
                CopyDir.TOSTDIN, "select * from fait_dvf", copy_format=FormatCopyVal.BIN
            ) as cp_rel,
            conn_dec.copy(
                CopyDir.FROMSTDIN, "fait_dvf", copy_format=FormatCopyVal.BIN
            ) as cp_dir,
        ):
            for d in cp_rel:
                cp_dir.write(d)


if __name__ == "__main__":
    main()
