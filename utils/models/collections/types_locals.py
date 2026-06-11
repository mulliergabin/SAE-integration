from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from utils.models.collections.bases import Bases


if TYPE_CHECKING:
    from utils.models.single.types_local import TypesLocal


@dataclass
class TypesLocals(Bases):
    _item: dict[str, "TypesLocal"] = field(default_factory=dict)