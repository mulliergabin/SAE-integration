from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

from utils.models.collections.parcelles import Parcelles
from utils.models.single.base import Base


@dataclass
class Mutation(Base):
    id_mutation: str
    nature_mutation: Optional[str] = None
    date_mutation: Optional[datetime] = None
    valeur_fonciere: Optional[float] = None
    numero_disposition: Optional[int] = None
    parcelles: Parcelles = field(default_factory=Parcelles)
