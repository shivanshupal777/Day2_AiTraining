from sqlalchemy import Column, Integer, String

from config.database import Base
 
class AstronautMission(Base):

    __tablename__ = "astronaut_missions"
 
    mission_id = Column(Integer, 
    primary_key=True, 
    index=True, 
    autoincrement=True)

    astronaut_name = Column(String(100), 
                            nullable=False)

    mission_name = Column(String(100),
                           nullable=False)

    destination = Column(String(100), 
                         nullable=False)

    mission_duration = Column(Integer, 
                              nullable=False)

    mission_status = Column(String(20), nullable=False)
    
 