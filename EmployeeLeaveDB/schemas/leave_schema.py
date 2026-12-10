from typing import Literal
from pydantic import BaseModel, Field
 
StatusType = Literal["Pending", "Approved", "Rejected"]
 
class LeaveCreate(BaseModel):
    employee_name: str = Field(min_length=1)
    department: str = Field(min_length=1)
    leave_type: str = Field(min_length=1)
    number_of_days: int = Field(ge=1, le=30)
    approval_status: StatusType = "Pending"
 
class LeaveUpdate(BaseModel):
    approval_status: StatusType
 
class LeaveResponse(BaseModel):
    leave_id: int
    employee_name: str
    department: str
    leave_type: str
    number_of_days: int
    approval_status: str
 
    class Config:
        from_attributes = True
 