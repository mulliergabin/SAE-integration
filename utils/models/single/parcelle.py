from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

from utils.models.collections.biens import Biens
from utils.models.single.base import Base


@dataclass
class Parcelle(Base):
    id_parcelle: str
    ancien_id_parcelle: Optional[str] = None
    id_adresse: Optional[str] = None
    biens: Biens = field(default_factory=Biens)
