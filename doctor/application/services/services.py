from typing import List, Optional
from domain.doctor import (Doctor, DoctorCreate, DoctorUpdate, DoctorStatus)
from application.ports.doctor_repository import (DoctorRepository)

class DoctorService:
    def __init__(self, repository: DoctorRepository):
        self.repository = repository

    def register_doctor(self, doctor_data: DoctorCreate) -> Doctor:
        """Caso de uso: Registrar nuevo usuario"""
        if not doctor_data.name or not doctor_data.email or not doctor_data.especialidad:
            raise ValueError("Name and email are required")
    
        existing_doctor = self.repository.find_by_email(doctor_data.email)
        if existing_doctor:
            raise ValueError(f"Email {doctor_data.email} is already registered")
        
        return self.repository.save(doctor_data)
    
    def get_doctor(self, doctor_id: str) -> Optional[Doctor]:
        """Caso de uso: Obtener usuario por ID"""
        return self.repository.find_by_id(doctor_id)

    def get_all_doctors(self) -> List[Doctor]:
        """Caso de uso: Listar todos los usuarios"""
        return self.repository.find_all()

    def update_doctor(self, doctor_id: str, doctor_update: DoctorUpdate) -> Optional[Doctor]:
        """Caso de uso: Actualizar usuario"""
        doctor = self.repository.find_by_id(doctor_id)
        if not doctor:
            return None
        
        if doctor_update.email and doctor_update.email != doctor.email:
            existing_doctor = self.repository.find_by_email(doctor_update.email)
            if existing_doctor:
                raise ValueError(f"Email {doctor_update.email} is already in use")
        
        return self.repository.update(doctor_id, doctor_update)

    def delete_doctor(self, doctor_id: str) -> bool:
        return self.repository.delete(doctor_id)

    def deactivate_doctor(self, doctor_id: str) -> Optional[Doctor]:
        doctor = self.repository.find_by_id(doctor_id)
        if not doctor:
            return None
        
        doctor.deactivate()
        return self.repository.update(doctor_id, DoctorUpdate(status=DoctorStatus.INACTIVE))

    def activate_doctor(self, doctor_id: str) -> Optional[Doctor]:
        doctor = self.repository.find_by_id(doctor_id)
        if not doctor:
            return None
        doctor.activate()
        return self.repository.update(doctor_id, DoctorUpdate(status=DoctorStatus.ACTIVE))