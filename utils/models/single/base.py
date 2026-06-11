from typing import Any
from pathlib import Path
from dataclasses import dataclass, fields


@dataclass
class Base:
    def _is_nested_value(self, value: Any) -> bool:
        from utils.models.collections.bases import Bases

        return isinstance(value, (Base, Bases))

    def as_dict(self) -> dict[str, Any]:
        return {
            field.name: getattr(self, field.name)
            for field in fields(self)
            if not self._is_nested_value(getattr(self, field.name))
        }

    def get_id(self) -> str:
        fallback: str = ""

        for field in fields(self):
            value = getattr(self, field.name)
            if self._is_nested_value(value):
                continue

            if value is None:
                continue

            if field.name.startswith(("id_", "code_")) or field.name == "id":
                return str(value)

            if not fallback:
                fallback = str(value)

        return fallback

    def merge(self, other: "Base") -> None:
        if type(self) is not type(other):
            raise TypeError(
                f"Cannot merge {type(other).__name__} into {type(self).__name__}"
            )

        from utils.models.collections.bases import Bases

        for field in fields(self):
            other_value = getattr(other, field.name)

            if other_value is None:
                continue

            current_value = getattr(self, field.name)

            if isinstance(current_value, Base) and isinstance(other_value, Base):
                current_value.merge(other_value)
            elif isinstance(current_value, Bases) and isinstance(other_value, Bases):
                current_value.merge(other_value)
            else:
                setattr(self, field.name, other_value)

    def keys(self) -> list[str]:
        return [
            field.name
            for field in fields(self)
            if not self._is_nested_value(getattr(self, field.name))
        ]

    def to_csv(self, path: Path) -> None:
        self._to_csv(path, set())

    def _to_csv(self, path: Path, seen: set[int]) -> None:
        import csv

        if id(self) in seen:
            return

        seen.add(id(self))
        path.mkdir(parents=True, exist_ok=True)
        file = path / f"{type(self).__name__}.csv"
        fieldnames = self.keys()

        if fieldnames:
            file_exists = file.exists()
            with file.open("a", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=fieldnames, delimiter=";")
                if not file_exists or file.stat().st_size == 0:
                    writer.writeheader()
                writer.writerow(self.as_dict())

        for field in fields(self):
            value = getattr(self, field.name)

            if isinstance(value, Base):
                value._to_csv(path, seen)

    def __setitem__(self, name: str, value: Any) -> None:
        setattr(self, name, value)

    def __getitem__(self, name: str) -> Any:
        return getattr(self, name)
