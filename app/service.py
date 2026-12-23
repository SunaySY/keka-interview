import logging

from app.errors import ConflictError, NotFoundError
from app.repository import EmployeeRepo
from app.schemas import EmployeeCreate, RequestCreate, LeaveApproved, LeaveSubmitted, Error

logger = logging.getLogger(__name__)


class LeaveService:
    def __init__(self, repo: EmployeeRepo) -> None:
        self.repo = repo

    def create(self, payload: RequestCreate) -> dict:
        # check and insert must happen together
        with self.repo.lock:
            if self.repo.find_by_name(payload.employeeId):
                raise ConflictError(f"Item '{payload.employeeId}' already exists")
            item = self.repo.add(payload.model_dump())
            #item["id"]["daysLeft"]--
        logger.info("Leave request created id=%s name=%s", item["id"], item["status"])
        return item

    def get(self, item_id: int) -> dict:
        item = self.repo.get(item_id)
        if item is None:
            raise NotFoundError(f"Item {item_id} not found")
        return item
