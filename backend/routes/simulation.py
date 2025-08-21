from fastapi import APIRouter
from models.simulation import SimulationRequest, SimulationResponse
from services.simulation_engine import run_simulation

router = APIRouter()

@router.post("/simulate", response_model=SimulationResponse)
def simulate(req: SimulationRequest):
    return run_simulation(req)
