from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel

class DoctorStatus(str, Enum):
    ACTIVE = "active"
    INACTIVE =  "inactive"

class Doctor(BaseModel):
    id: str
    name: str
    email: str
    especialidad: str
    status: DoctorStatus = DoctorStatus.ACTIVE
    created_at: datetime
    
    def activate(self):
        self.status = DoctorStatus.ACTIVE
        
    def deactivate(self):
        self.status = DoctorStatus.INACTIVE
        
    def is_active(self) -> bool:
        return self.status == DoctorStatus.ACTIVE
    
class DoctorCreate(BaseModel):
    name: str
    email: str
    especialidad: str

class DoctorUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    status: Optional[DoctorStatus] = None
    especialidad: Optional[str] = None