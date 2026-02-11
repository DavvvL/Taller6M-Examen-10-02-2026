import uvicorn
from fastapi import FastAPI, HTTPException, Depends
from typing import List
from application.services.services import DoctorService
from infrastructure.adapters.doctor_repository import InMemoryDoctorRepository
from domain.doctor import Doctor, DoctorCreate, DoctorUpdate

app = FastAPI(title="Sistema Restaurante - Microservicios para Doctores")

# --- Dependencias ---
doctor_repository = InMemoryDoctorRepository()
doctor_service = DoctorService(doctor_repository)

def get_service():
    return doctor_service

# --- Endpoints CRUD ---

@app.post("/doctors/", response_model=Doctor)
def create_doctor(doctor: DoctorCreate, service: DoctorService = Depends(get_service)):
    try:
        return service.register_doctor(doctor)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/doctors/", response_model=List[Doctor])
def get_doctors(service: DoctorService = Depends(get_service)):
    return service.get_all_doctors()

@app.get("/doctors/{doctor_id}", response_model=Doctor)
def get_doctor(doctor_id: str, service: DoctorService = Depends(get_service)):
    doctor = service.get_doctor(doctor_id)
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor no encontrado")
    return doctor

@app.put("/doctors/{doctor_id}", response_model=Doctor)
def update_doctor(doctor_id: str, doctor_update: DoctorUpdate, service: DoctorService = Depends(get_service)):
    try:
        doctor = service.update_doctor(doctor_id, doctor_update)
        if not doctor:
            raise HTTPException(status_code=404, detail="Doctor no encontrado")
        return doctor
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/doctors/{doctor_id}")
def delete_doctor(doctor_id: str, service: DoctorService = Depends(get_service)):
    success = service.delete_doctor(doctor_id)
    if not success:
        raise HTTPException(status_code=404, detail="Doctor no encontrado")
    return {"message": "Doctor eliminado correctamente"}

# --- Bloque de ejecución automática ---
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8001, reload=True)