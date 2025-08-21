from scipy.optimize import minimize_scalar
from models.optimize import OptimizeRequest, OptimizeResponse
from services.simulation_engine import run_simulation

def objective(Q, req):
    req.Q = Q
    sim = run_simulation(req)
    final_temp = sim.temperature[-1]
    return abs(final_temp - req.target_temperature)

def optimize_heater_power(req: OptimizeRequest) -> OptimizeResponse:
    res = minimize_scalar(objective, bounds=(0, 100), args=(req,), method='bounded')
    best_Q = res.x
    req.Q = best_Q
    sim = run_simulation(req)
    energy = best_Q * req.duration
    return OptimizeResponse(recommended_Q=best_Q, estimated_energy=energy)
