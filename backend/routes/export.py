from fastapi import APIRouter, Response
from fastapi.responses import StreamingResponse
from models.simulation import SimulationRequest
from services.simulation_engine import run_simulation
from utils.export_utils import generate_pdf, generate_csv
import io

router = APIRouter()

@router.get("/export/pdf")
def export_pdf(req: SimulationRequest):
    sim = run_simulation(req)
    pdf_bytes = generate_pdf(sim)
    return StreamingResponse(io.BytesIO(pdf_bytes), media_type="application/pdf", headers={"Content-Disposition": "attachment; filename=simulation_report.pdf"})

@router.get("/export/csv")
def export_csv(req: SimulationRequest):
    sim = run_simulation(req)
    csv_bytes = generate_csv(sim)
    return StreamingResponse(io.BytesIO(csv_bytes), media_type="text/csv", headers={"Content-Disposition": "attachment; filename=simulation_data.csv"})
