from fastapi import FastAPI
from routes import simulation, optimize, export

app = FastAPI(title="Stirred Tank Heater Digital Twin")
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Stirred Tank Heater Digital Twin")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Or ["http://localhost:3000"] for dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include all API routers
app.include_router(simulation.router, prefix="/api")
app.include_router(optimize.router, prefix="/api")
app.include_router(export.router, prefix="/api")

"""
API Endpoints:
POST /api/simulate   - Run simulation
POST /api/optimize   - Recommend optimal heater power
GET  /api/export/pdf - Export simulation report as PDF
GET  /api/export/csv - Export simulation data as CSV
"""
