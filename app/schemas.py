from pydantic import BaseModel, ConfigDict, Field


class EmployeeCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    empID: str
    name: str
    daysLeft: int

class RequestCreate(BaseModel):
    employeeId: str
    days: int
    reason: str

class LeaveSubmitted(BaseModel):
    leaveID: str
    employeeID: str
    days: int
    status: str

class LeaveApproved(BaseModel):
    leaveID: str
    status: str
    daysLeft: int

class Error(BaseModel):
    error: str
    reason: str

