from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from utils.models.collections.bases import Bases


if TYPE_CHECKING:
    from utils.models.single.ville import Ville


@dataclass
class Villes(Bases):
    _item: dict[str, "Ville"] = field(default_factory=dict)