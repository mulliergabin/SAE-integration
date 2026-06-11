from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from utils.models.single.base import Base


@dataclass
class Bien(Base):
    id_bien: str
    surface_reelle_bati: Optional[float] = None
    nombre_pieces_principale: Optional[int] = None
    numero_volume: Optional[str] = None
    lot1: Optional[str] = None
    lot1_surface_carrez: Optional[str] = None
    lot2: Optional[str] = None
    lot2_surface_carrez: Optional[str] = None
    lot3: Optional[str] = None
    lot3_surface_carrez: Optional[str] = None
    lot4: Optional[str] = None
    lot4_surface_carrez: Optional[str] = None
    lot5: Optional[str] = None
    lot5_surface_carrez: Optional[str] = None
    surface_terrain: Optional[str] = None
    nombre_lots: Optional[str] = None
    code_nature: Optional[str] = None
    code_nature_special: Optional[str] = None
    id_type_local: Optional[str] = None
