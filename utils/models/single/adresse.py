from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from utils.models.single.base import Base


@dataclass
class Adresse(Base):
    id_adresse: str
    numero: Optional[str] = None
    nom_voie: Optional[str] = None
    code_voie: Optional[str] = None
    suffixe: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    id_commune: Optional[str] = None
