from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from utils.models.collections.bases import Bases


if TYPE_CHECKING:
    from utils.models.single.nature import Nature


@dataclass
class Natures(Bases):
    _item: dict[str, "Nature"] = field(default_factory=dict)