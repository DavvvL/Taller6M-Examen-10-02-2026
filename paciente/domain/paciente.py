from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel

class PacienteStatus(str, Enum):
    ACTIVE = "active"
    INACTIVE =  "inactive"

class Paciente(BaseModel):
    id: str
    username: str
    email: str
    status: PacienteStatus = PacienteStatus.ACTIVE
    created_at: datetime
    
    def activate(self):
        self.status = PacienteStatus.ACTIVE
        
    def deactivate(self):
        self.status = PacienteStatus.INACTIVE
        
    def is_active(self) -> bool:
        return self.status == PacienteStatus.ACTIVE
    
class PacienteCreate(BaseModel):
    username: str
    email: str

class PacienteUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    status: Optional[PacienteStatus] = None