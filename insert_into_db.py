from pathlib import Path
from dotenv import load_dotenv

from utils.db import create_database
from utils.loader import stream_mutations_from_csv
from utils.export import to_csv

load_dotenv()


def main():
    create_database()
    muts, villes, addresses, natures, natures_spe, types_loc = (
        stream_mutations_from_csv(Path("data/dvf.csv"), show_progress=True)
    )
    to_csv(
        Path("data/export/"), muts, villes, addresses, natures, natures_spe, types_loc
    )


if __name__ == "__main__":
    main()
