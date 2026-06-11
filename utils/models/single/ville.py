from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from utils.models.single.base import Base


@dataclass
class Ville(Base):
    code_commune: str
    nom_ville: Optional[str] = None
    code_postal: Optional[str] = None
    ancien_nom: Optional[str] = None
    ancien_code_commune: Optional[str] = None
    code_departement: Optional[str] = None

    def get_id(self) -> str:
        return self.code_commune
