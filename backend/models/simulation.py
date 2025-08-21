from pydantic import BaseModel, Field
from typing import List

class SimulationRequest(BaseModel):
    Ti: float = Field(..., description="Inlet temperature (°C)")
    Q: float = Field(..., description="Heater power (kW)")
    F: float = Field(..., description="Volumetric flow rate (L/min)")
    V: float = Field(..., description="Tank volume (L)")
    rhoCp: float = Field(..., description="Specific heat capacity (kcal/L°C)")
    T0: float = Field(..., description="Initial tank temperature (°C)")
    duration: float = Field(..., description="Simulation duration (min)")
    timestep: float = Field(..., description="Simulation timestep (min)")

class SimulationResponse(BaseModel):
    time: List[float]
    temperature: List[float]
