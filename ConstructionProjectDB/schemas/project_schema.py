from typing import Optional

from pydantic import BaseModel, ConfigDict, Field
 
 
class ProjectBase(BaseModel):

    project_name: str = Field( min_length=1, max_length=150)

    location: str = Field(min_length=1, max_length=150)

    project_manager: str = Field( min_length=1, max_length=100)

    budget: float = Field( gt=0)

    completion_percentage: int = Field( ge=0, le=100)
 
 
class ProjectCreate(ProjectBase):

    pass
 
 
class ProjectUpdate(BaseModel):

    project_name: Optional[str] = Field( min_length=1, max_length=150)

    location: Optional[str] = Field( min_length=1, max_length=150)

    project_manager: Optional[str] = Field(min_length=1, max_length=100)

    budget: Optional[float] = Field(gt=0)

    completion_percentage: Optional[int] = Field( ge=0, le=100)
 
 
class ProjectResponse(ProjectBase):

    project_id: int
 
    model_config = ConfigDict(from_attributes=True)
 