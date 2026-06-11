from dataclasses import dataclass
from typing import Optional

from utils.models.single.base import Base


@dataclass
class Nature(Base):
    code_nature: str
    lib_nature: Optional[str] = None
