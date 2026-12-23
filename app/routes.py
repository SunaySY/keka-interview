from fastapi import APIRouter, status

from app.repository import EmployeeRepo
from app.schemas import EmployeeCreate, LeaveApproved, LeaveSubmitted, RequestCreate, Error
from app.service import LeaveService

router = APIRouter()
service = LeaveService(EmployeeRepo())


@router.post("/leaves", response_model=LeaveSubmitted, status_code=status.HTTP_201_CREATED)
def create_item(payLoad: RequestCreate):
    return service.create(payLoad)


@router.post("/leaves/{leave_id}/approve", response_model=LeaveApproved)
def get_item(item_id: int):
    return service.get(item_id)