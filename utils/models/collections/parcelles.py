from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from utils.models.collections.bases import Bases


if TYPE_CHECKING:
    from utils.models.single.parcelle import Parcelle


@dataclass
class Parcelles(Bases):
    _item: dict[str, "Parcelle"] = field(default_factory=dict)