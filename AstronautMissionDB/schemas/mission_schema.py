from typing import Literal, Optional

from pydantic import BaseModel, Field, ConfigDict
 
ValidStatus = Literal["Planned", "Active", "Completed"]
 
class MissionBase(BaseModel):

    astronaut_name: str = Field(min_length=1, max_length=100)

    mission_name: str = Field( min_length=1, max_length=100)

    destination: str = Field( min_length=1, max_length=100)

    mission_duration: int = Field(gt=0)

    mission_status: ValidStatus
 
class MissionCreate(MissionBase):

    pass
 
class MissionUpdate(BaseModel):

    astronaut_name: Optional[str] = Field(min_length=1, max_length=100)

    mission_name: Optional[str] = Field(min_length=1, max_length=100)

    destination: Optional[str] = Field(min_length=1, max_length=100)

    mission_duration: Optional[int] = Field( gt=0)

    mission_status: Optional[ValidStatus] = None
 
class MissionResponse(MissionBase):

    mission_id: int
 
    model_config = ConfigDict(from_attributes=True)
 