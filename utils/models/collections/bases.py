from pathlib import Path
from typing import Any
from dataclasses import dataclass, field

from utils.models.single.base import Base


@dataclass
class Bases:
    _item: dict[str, Any] = field(default_factory=dict)

    def _add(self, data: Base):
        id_item = data.get_id()
        if id_item is None or len(id_item) == 0:
            return None

        if id_item in self._item:
            self._item[id_item].merge(data)
        else:
            self._item[id_item] = data

    def merge(self, other: "Bases") -> None:
        for data in other:
            self.append(data)

    def append(self, data: "Base | Bases"):
        if isinstance(data, Base):
            self._add(data)
        elif data is None:
            return
        else:
            for d in data:
                self.append(d)

    def to_csv(self, path: Path) -> None:
        self._to_csv(path, set())

    def _to_csv(self, path: Path, seen: set[int]) -> None:
        import csv

        if id(self) in seen:
            return

        seen.add(id(self))
        if not self._item:
            return

        path.mkdir(parents=True, exist_ok=True)
        file = path / f"{type(self).__name__}.csv"
        first_item = next(iter(self._item.values()))
        fieldnames = first_item.keys()

        file_exists = file.exists()
        with file.open("a", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=";")
            if not file_exists or file.stat().st_size == 0:
                writer.writeheader()
            for data in self:
                writer.writerow(data.as_dict())
                data._to_csv(path, seen)

    def pop(self):
        return self._item.popitem()

    def __iter__(self):
        return iter(self._item.values())

    def __len__(self):
        return len(self._item)
