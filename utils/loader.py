from __future__ import annotations

import csv
import hashlib
from datetime import datetime
from pathlib import Path
from typing import Dict, Optional

from utils.models import (
    Mutation,
    Mutations,
    Villes,
    Adresses,
    Natures,
    NaturesSpe,
    TypesLocals,
)
from utils.models.single.parcelle import Parcelle
from utils.models.single.bien import Bien
from utils.models.single.nature import Nature
from utils.models.single.nature_spe import NatureSpe
from utils.models.single.types_local import TypesLocal
from utils.models.single.adresse import Adresse
from utils.models.single.ville import Ville


CSV_COLS = [
    "id_mutation",
    "date_mutation",
    "numero_disposition",
    "nature_mutation",
    "valeur_fonciere",
    "adresse_numero",
    "adresse_suffixe",
    "adresse_nom_voie",
    "adresse_code_voie",
    "code_postal",
    "code_commune",
    "nom_commune",
    "code_departement",
    "ancien_code_commune",
    "ancien_nom_commune",
    "id_parcelle",
    "ancien_id_parcelle",
    "numero_volume",
    "lot1_numero",
    "lot1_surface_carrez",
    "lot2_numero",
    "lot2_surface_carrez",
    "lot3_numero",
    "lot3_surface_carrez",
    "lot4_numero",
    "lot4_surface_carrez",
    "lot5_numero",
    "lot5_surface_carrez",
    "nombre_lots",
    "code_type_local",
    "type_local",
    "surface_reelle_bati",
    "nombre_pieces_principales",
    "code_nature_culture",
    "nature_culture",
    "code_nature_culture_speciale",
    "nature_culture_speciale",
    "surface_terrain",
    "longitude",
    "latitude",
]

VILLES = Villes()
ADDRESSES = Adresses()
NATURES = Natures()
NATURES_SPE = NaturesSpe()
TYPES_LOCALS = TypesLocals()


def _sha_from_values(values: Dict[str, Optional[str]]) -> str:
    parts = []
    for k in sorted(values.keys()):
        v = values.get(k) or ""
        parts.append(f"{k}={v}")
    s = "|".join(parts)
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def _try_date(value: Optional[str]) -> Optional[datetime]:
    if not value:
        return None
    return datetime.strptime(value, "%Y-%m-%d")


def _try_float(value: Optional[str]) -> Optional[float]:
    if not value:
        return None
    return float(value)


def _try_int(value: Optional[str]) -> Optional[int]:
    if not value:
        return None
    return int(value)


def _try_str(value: Optional[str]) -> Optional[str]:
    value.strip()
    if not value:
        return None
    return value


def treat_row(row: dict[str, Optional[str]]) -> tuple[Mutation, dict]:
    """Process a CSV row and return a Mutation with its related objects.

    Returns a tuple of (Mutation, dict of related collections for merging).
    """

    # determine mutation id
    mutation = Mutation(
        id_mutation=_try_str(row["id_mutation"]),
        nature_mutation=_try_str(row["nature_mutation"]),
        date_mutation=_try_date(row["date_mutation"]),
        valeur_fonciere=_try_float(row["valeur_fonciere"]),
        numero_disposition=_try_str(row["numero_disposition"]),
    )

    adresse = Adresse(
        id_adresse=None,
        numero=row["adresse_numero"],
        nom_voie=row["adresse_nom_voie"],
        code_voie=row["adresse_code_voie"],
        suffixe=row["adresse_suffixe"],
        latitude=_try_float(row["latitude"]),
        longitude=_try_float(row["longitude"]),
    )

    ville = Ville(
        code_commune=row["code_commune"],
        nom_ville=row["nom_commune"],
        code_postal=row["code_postal"],
        ancien_nom=row["ancien_nom_commune"],
        ancien_code_commune=row["ancien_code_commune"],
        code_departement=row["code_departement"],
    )
    VILLES.append(ville)

    adresse.id_commune = ville.get_id()
    adresse.id_adresse = _sha_from_values(adresse.as_dict())

    ADDRESSES.append(adresse)

    parcelle = Parcelle(
        id_parcelle=row["id_parcelle"],
        ancien_id_parcelle=row["ancien_id_parcelle"],
        id_adresse=adresse.get_id(),
    )

    bien = Bien(
        id_bien=None,
        surface_reelle_bati=_try_int(row["surface_reelle_bati"]),
        nombre_pieces_principale=_try_int(row["nombre_pieces_principales"]),
        numero_volume=row["numero_volume"],
        lot1=row["lot1_numero"],
        lot1_surface_carrez=row["lot1_surface_carrez"],
        lot2=row["lot2_numero"],
        lot2_surface_carrez=row["lot2_surface_carrez"],
        lot3=row["lot3_numero"],
        lot3_surface_carrez=row["lot3_surface_carrez"],
        lot4=row["lot4_numero"],
        lot4_surface_carrez=row["lot4_surface_carrez"],
        lot5=row["lot5_numero"],
        lot5_surface_carrez=row["lot5_surface_carrez"],
        surface_terrain=_try_int(row["surface_terrain"]),
        nombre_lots=_try_int(row["nombre_lots"]),
        id_type_local=None,
    )
    types_local = TypesLocal(
        id_local=row["code_type_local"],
        lib_local=row["type_local"],
    )
    bien.id_type_local = types_local.get_id()
    bien.id_bien = _sha_from_values(bien.as_dict())
    TYPES_LOCALS.append(types_local)

    nature = Nature(
        code_nature=_try_str(row["code_nature_culture"]),
        lib_nature=_try_str(row["nature_culture"]),
    )
    nature_speciale = NatureSpe(
        code_nature_spe=row["code_nature_culture_speciale"],
        lib_nature_spe=row["nature_culture_speciale"],
    )

    NATURES.append(nature)
    NATURES_SPE.append(nature_speciale)

    bien.code_nature = nature.get_id()
    bien.code_nature_speciale = nature_speciale.get_id()
    parcelle.biens.append(bien)

    mutation.parcelles.append(parcelle)

    return mutation


def stream_csv(path: Path) -> dict:
    with path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            yield row


def stream_mutations_from_csv(path: Path, show_progress: bool = False) -> Mutations:
    """Build and return a `Mutations` collection from the DVF CSV.

    The function will read the CSV row-by-row and construct collections for
    Mutations, Parcelles, Biens, Adresses, Villes, Departements, Natures,
    NaturesSpe and TypesLocals. When an id is missing it will be generated
    deterministically using SHA256 of relevant row values. Objects with the
    same id will be merged using their `merge` methods.
    """

    # lazy imports for collections to avoid cycles at module import time
    from utils.models.collections.mutations import Mutations

    mutations = Mutations()
    for row in stream_csv(path):
        mutations.append(treat_row(row))
    return mutations, VILLES, ADDRESSES, NATURES, NATURES_SPE, TYPES_LOCALS
