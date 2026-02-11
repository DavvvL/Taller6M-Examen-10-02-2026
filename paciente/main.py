from fastapi import FastAPI, HTTPException, Depends
from typing import List
from application.services.services import PacienteService
from infrastructure.adapters.paciente_repository import InMemoryPacienteRepository
from domain.paciente import Paciente, PacienteCreate, PacienteUpdate

app = FastAPI(title="Sistema Hospitalario - Microservicios para Pacientes")

# --- Dependencias ---
paciente_repository = InMemoryPacienteRepository()
paciente_service = PacienteService(paciente_repository)

def get_service():
    return paciente_service

# --- Endpoints CRUD ---

@app.post("/pacientes/", response_model=Paciente)
def create_paciente(paciente: PacienteCreate, service: PacienteService = Depends(get_service)):
    try:
        return service.register_paciente(paciente)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/pacientes/", response_model=List[Paciente])
def get_pacientes(service: PacienteService = Depends(get_service)):
    return service.get_all_pacientes()

@app.get("/pacientes/{paciente_id}", response_model=Paciente)
def get_paciente(paciente_id: str, service: PacienteService = Depends(get_service)):
    paciente = service.get_paciente(paciente_id)
    if not paciente:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")
    return paciente

@app.put("/pacientes/{paciente_id}", response_model=Paciente)
def update_paciente(paciente_id: str, paciente_update: PacienteUpdate, service: PacienteService = Depends(get_service)):
    try:
        paciente = service.update_paciente(paciente_id, paciente_update)
        if not paciente:
            raise HTTPException(status_code=404, detail="Paciente no encontrado")
        return paciente
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/pacientes/{paciente_id}")
def delete_paciente(paciente_id: str, service: PacienteService = Depends(get_service)):
    success = service.delete_paciente(paciente_id)
    if not success:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")
    return {"message": "Paciente eliminado correctamente"}

