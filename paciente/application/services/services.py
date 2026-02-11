from typing import List, Optional
from domain.paciente import (Paciente, PacienteCreate, PacienteUpdate, PacienteStatus)
from application.ports.paciente_repository import (PacienteRepository)

class PacienteService:
    def __init__(self, repository: PacienteRepository):
        self.repository = repository

    def register_paciente(self, paciente_data: PacienteCreate) -> Paciente:
        """Caso de uso: Registrar nuevo usuario"""
        if not paciente_data.username or not paciente_data.email:
            raise ValueError("Username and email are required")
    
        existing_paciente = self.repository.find_by_email(paciente_data.email)
        if existing_paciente:
            raise ValueError(f"Email {paciente_data.email} is already registered")
        
        return self.repository.save(paciente_data)
    
    def get_paciente(self, paciente_id: str) -> Optional[Paciente]:
        """Caso de uso: Obtener usuario por ID"""
        return self.repository.find_by_id(paciente_id)

    def get_all_pacientes(self) -> List[Paciente]:
        """Caso de uso: Listar todos los usuarios"""
        return self.repository.find_all()

    def update_paciente(self, paciente_id: str, paciente_update: PacienteUpdate) -> Optional[Paciente]:
        """Caso de uso: Actualizar usuario"""
        paciente = self.repository.find_by_id(paciente_id)
        if not paciente:
            return None
        
        if paciente_update.email and paciente_update.email != paciente.email:
            existing_paciente = self.repository.find_by_email(paciente_update.email)
            if existing_paciente:
                raise ValueError(f"Email {paciente_update.email} is already in use")
        
        return self.repository.update(paciente_id, paciente_update)

    def delete_paciente(self, paciente_id: str) -> bool:
        return self.repository.delete(paciente_id)

    def deactivate_paciente(self, paciente_id: str) -> Optional[Paciente]:
        paciente = self.repository.find_by_id(paciente_id)
        if not paciente:
            return None
        
        paciente.deactivate()
        return self.repository.update(paciente_id, PacienteUpdate(status=PacienteStatus.INACTIVE))

    def activate_paciente(self, paciente_id: str) -> Optional[Paciente]:
        paciente = self.repository.find_by_id(paciente_id)
        if not paciente:
            return None
        paciente.activate()
        return self.repository.update(paciente_id, PacienteUpdate(status=PacienteStatus.ACTIVE))