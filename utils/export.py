import csv
from pathlib import Path
from contextlib import contextmanager

from utils.models import Mutations
from utils.fieldnames import (
    MUTATION,
    ADRESSE,
    TRANSFER,
    TYPE_LOCAL,
    BIEN,
    PARCELLE,
    VILLE,
    NATURE,
    NATURE_SPE,
)


@contextmanager
def _open(path, mode = "w"):
    with open(path, mode, encoding="utf-8", newline="") as f:
        yield f


def to_csv(
    path: Path, mutations: Mutations, villes, adresses, natures, natures_spe, types_loc
):

    with (
        _open(path / "mutations.csv") as f_mut,
        _open(path / "villes.csv") as f_villes,
        _open(path / "parcelles.csv") as f_parc,
        _open(path / "adresses.csv") as f_add,
        _open(path / "biens.csv") as f_bie,
        _open(path / "natures_spe.csv") as f_nspe,
        _open(path / "natures.csv") as f_nat,
        _open(path / "transferts.csv") as f_tra,
        _open(path / "types_local.csv") as f_tloc,
    ):
        mut_writer = csv.DictWriter(f_mut, fieldnames=MUTATION)
        vill_writer = csv.DictWriter(f_villes, fieldnames=VILLE)
        parc_writer = csv.DictWriter(f_parc, fieldnames=PARCELLE)
        add_writer = csv.DictWriter(f_add, fieldnames=ADRESSE)
        bie_writer = csv.DictWriter(f_bie, fieldnames=BIEN)
        nspe_writer = csv.DictWriter(f_nspe, fieldnames=NATURE_SPE)
        nat_writer = csv.DictWriter(f_nat, fieldnames=NATURE)
        tra_writer = csv.DictWriter(f_tra, fieldnames=TRANSFER)
        tloc_writer = csv.DictWriter(f_tloc, fieldnames=TYPE_LOCAL)

        while len(mutations) != 0:
            mutation = mutations.pop()[1]
            parcelles = mutation.parcelles
            mutation = mutation.as_dict()

            for parcelle in parcelles:
                tra_writer.writerow(
                    {
                        "id_parcelle": parcelle.id_parcelle,
                        "id_mutation": mutation["id_mutation"],
                    }
                )
                for bien in parcelle.biens:
                    bien = bien.as_dict()
                    bien["id_parcelle"] = parcelle.id_parcelle

                    bie_writer.writerow(bien)

                parcelle = parcelle.as_dict()
                parc_writer.writerow(parcelle)
            mut_writer.writerow(mutation)

        for adresse in adresses:
            adresse = adresse.as_dict()
            add_writer.writerow(adresse)

        for nature in natures:
            nat_writer.writerow(nature.as_dict())

        for nature_spe in natures_spe:
            nspe_writer.writerow(nature_spe.as_dict())

        for ville in villes:
            vill_writer.writerow(ville.as_dict())

        for type_loc in types_loc:
            tloc_writer.writerow(type_loc.as_dict())
