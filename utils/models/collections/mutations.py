from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from utils.models.collections.bases import Bases


if TYPE_CHECKING:
    from utils.models.single.mutation import Mutation


@dataclass
class Mutations(Bases):
    _item: dict[str, "Mutation"] = field(default_factory=dict)

    