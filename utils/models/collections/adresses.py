from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from utils.models.collections.bases import Bases


if TYPE_CHECKING:
    from utils.models.single.adresse import Adresse


@dataclass
class Adresses(Bases):
    _item: dict[str, "Adresse"] = field(default_factory=dict)