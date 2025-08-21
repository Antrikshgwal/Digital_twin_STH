import numpy as np
from scipy.integrate import solve_ivp
from models.simulation import SimulationRequest, SimulationResponse

def tank_ode(t, T, Ti, Q, F, V, rhoCp):
    dTdt = (F/V)*(Ti - T) + Q/(V*rhoCp)
    return dTdt

def run_simulation(req: SimulationRequest) -> SimulationResponse:
    t_span = (0, req.duration)
    t_eval = np.arange(0, req.duration, req.timestep)
    if len(t_eval) == 0 or t_eval[-1] < req.duration:
        t_eval = np.append(t_eval, req.duration)
    sol = solve_ivp(
        tank_ode, t_span, [req.T0], t_eval=t_eval,
        args=(req.Ti, req.Q, req.F, req.V, req.rhoCp)
    )
    return SimulationResponse(time=sol.t.tolist(), temperature=[float(x) for x in sol.y[0]])
