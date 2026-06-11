from dataclasses import dataclass
from typing import Optional

from utils.models.single.base import Base


@dataclass
class NatureSpe(Base):
    code_nature_spe: str
    lib_nature_spe: Optional[str] = None