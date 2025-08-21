from fastapi import APIRouter
from models.optimize import OptimizeRequest, OptimizeResponse
from services.optimize_engine import optimize_heater_power

router = APIRouter()

@router.post("/optimize", response_model=OptimizeResponse)
def optimize(req: OptimizeRequest):
    """Suggest optimal heater power Q for target temperature and constraints."""
    return optimize_heater_power(req)
