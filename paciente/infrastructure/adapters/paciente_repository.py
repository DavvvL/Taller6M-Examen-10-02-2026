from typing import List, Optional
import uuid
from datetime import datetime
from domain.paciente import Paciente, PacienteCreate, PacienteUpdate, PacienteStatus
from application.ports.paciente_repository import PacienteRepository

class InMemoryPacienteRepository(PacienteRepository):
    def __init__(self):
        self.pacientes = {} # Simulación de base de datos

    def save(self, paciente_data: PacienteCreate) -> Paciente:
        paciente_id = str(uuid.uuid4())
        new_paciente = Paciente(
            id=paciente_id,
            username=paciente_data.username,
            email=paciente_data.email,
            created_at=datetime.now(),
            status=PacienteStatus.ACTIVE
        )
        self.pacientes[paciente_id] = new_paciente
        return new_paciente

    def find_by_id(self, paciente_id: str) -> Optional[Paciente]:
        return self.pacientes.get(paciente_id)

    def find_by_email(self, email: str) -> Optional[Paciente]:
        for paciente in self.pacientes.values():
            if paciente.email == email:
                return paciente
        return None

    def find_all(self) -> List[Paciente]:
        return list(self.pacientes.values())

    def update(self, paciente_id: str, paciente_update: PacienteUpdate) -> Optional[Paciente]:
        if paciente_id not in self.pacientes:
            return None
        
        current_paciente = self.pacientes[paciente_id]
        
        updated_data = current_paciente.dict()
        update_dict = paciente_update.dict(exclude_unset=True)
        updated_data.update(update_dict)
        
        updated_paciente = Paciente(**updated_data)
        self.pacientes[paciente_id] = updated_paciente
        return updated_paciente

    def delete(self, paciente_id: str) -> bool:
        if paciente_id in self.pacientes:
            del self.pacientes[paciente_id]
            return True
        return False