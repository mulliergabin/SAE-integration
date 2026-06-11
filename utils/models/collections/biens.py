from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from utils.models.collections.bases import Bases


if TYPE_CHECKING:
    from utils.models.single.bien import Bien


@dataclass
class Biens(Bases):
    _item: dict[str, "Bien"] = field(default_factory=dict)