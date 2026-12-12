from typing import Literal

from pydantic import BaseModel, ConfigDict, Field
 
PriorityType = Literal["Low", "Medium", "High"]

StatusType = Literal["Open", "In Progress", "Resolved"]
 
 
class TicketCreate(BaseModel):

    employee_name: str = Field(min_length=1, max_length=100)

    issue_category: str = Field( min_length=1, max_length=100)

    description: str = Field( min_length=1, max_length=500)

    priority: PriorityType

    status: StatusType = "Open"
 
 
class TicketStatusUpdate(BaseModel):

    status: StatusType
 
 
class TicketResponse(BaseModel):

    ticket_id: int

    employee_name: str

    issue_category: str

    description: str

    priority: PriorityType

    status: StatusType
 
    model_config = ConfigDict(from_attributes=True)
 