from pydantic import BaseModel, Field

class OptimizeRequest(BaseModel):
    target_temperature: float = Field(..., description="Target tank temperature (°C)")
    Ti: float = Field(..., description="Inlet temperature (°C)")
    F: float = Field(..., description="Volumetric flow rate (L/min)")
    V: float = Field(..., description="Tank volume (L)")
    rhoCp: float = Field(..., description="Specific heat capacity (kcal/L°C)")
    T0: float = Field(..., description="Initial tank temperature (°C)")
    duration: float = Field(..., description="Time to reach target (min)")

class OptimizeResponse(BaseModel):
    recommended_Q: float
    estimated_energy: float
