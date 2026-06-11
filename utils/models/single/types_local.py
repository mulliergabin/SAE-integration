from dataclasses import dataclass
from typing import Optional

from utils.models.single.base import Base


@dataclass
class TypesLocal(Base):
    id_local: str
    lib_local: Optional[str] = None