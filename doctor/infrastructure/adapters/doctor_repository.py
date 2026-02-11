from typing import List, Optional
import uuid
from datetime import datetime
from domain.doctor import Doctor, DoctorCreate, DoctorUpdate, DoctorStatus
from application.ports.doctor_repository import DoctorRepository

class InMemoryDoctorRepository(DoctorRepository):
    def __init__(self):
        self.doctors = {} # Simulación de base de datos

    def save(self, doctor_data: DoctorCreate) -> Doctor:
        doctor_id = str(uuid.uuid4())
        new_doctor = Doctor(
            id=doctor_id,
            name=doctor_data.name,
            email=doctor_data.email,
            especialidad=doctor_data.especialidad,
            created_at=datetime.now(),
            status=DoctorStatus.ACTIVE
        )
        self.doctors[doctor_id] = new_doctor
        return new_doctor

    def find_by_id(self, doctor_id: str) -> Optional[Doctor]:
        return self.doctors.get(doctor_id)

    def find_by_email(self, email: str) -> Optional[Doctor]:
        for doctor in self.doctors.values():
            if doctor.email == email:
                return doctor
        return None

    def find_all(self) -> List[Doctor]:
        return list(self.doctors.values())

    def update(self, doctor_id: str, doctor_update: DoctorUpdate) -> Optional[Doctor]:
        if doctor_id not in self.doctors:
            return None
        
        current_doctor = self.doctors[doctor_id]
        
        updated_data = current_doctor.dict()
        update_dict = doctor_update.dict(exclude_unset=True)
        updated_data.update(update_dict)
        
        updated_doctor = Doctor(**updated_data)
        self.doctors[doctor_id] = updated_doctor
        return updated_doctor

    def delete(self, doctor_id: str) -> bool:
        if doctor_id in self.doctors:
            del self.doctors[doctor_id]
            return True
        return False