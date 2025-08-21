import pytest
from models.simulation import SimulationRequest
from services.simulation_engine import run_simulation

def test_run_simulation_basic():
    req = SimulationRequest(
        Ti=25.0, Q=10.0, F=5.0, V=100.0, rhoCp=1.0, T0=20.0, duration=10.0, timestep=1.0
    )
    res = run_simulation(req)
    assert len(res.time) == 11
    assert len(res.temperature) == 11
    assert res.temperature[0] == pytest.approx(20.0)
    assert res.temperature[-1] > 20.0
