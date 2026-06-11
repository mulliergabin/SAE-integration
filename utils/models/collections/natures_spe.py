from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from utils.models.collections.bases import Bases


if TYPE_CHECKING:
    from utils.models.single.nature_spe import NatureSpe


@dataclass
class NaturesSpe(Bases):
    _item: dict[str, "NatureSpe"] = field(default_factory=dict)