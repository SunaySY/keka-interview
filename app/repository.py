from itertools import count
from threading import Lock


class EmployeeRepo:
    def __init__(self) -> None:
        self._items: dict[int, dict] = {}
        self._ids = count(1)
        self.lock = Lock()

    def add(self, data: dict) -> dict:
        item = {"id": next(self._ids), **data}
        self._items[item["id"]] = item
        return item

    def get(self, empID: int) -> dict | None:
        return self._items.get(empID)

    def find_by_name(self, name: str) -> dict | None:
        wanted = name.casefold()
        return next(
            (i for i in self._items.values() if i["name"].casefold() == wanted),
            None,
        )

    def find_by_id(self, employeeId: str) -> dict | None:
        wanted = employeeId.casefold()
        return next(
            (i for i in self._items.values() if i["employeeId"].casefold()==wanted),
            None
        )

    def check_days(self, days:int):
        return next(
            (i for i in self._items.values() if self.find_by_id(i["employeeId"])),
        )