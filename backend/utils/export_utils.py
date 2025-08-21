import csv
import io
from reportlab.pdfgen import canvas
from models.simulation import SimulationResponse

def generate_csv(sim: SimulationResponse) -> bytes:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["time", "temperature"])
    for t, temp in zip(sim.time, sim.temperature):
        writer.writerow([t, temp])
    return output.getvalue().encode()

def generate_pdf(sim: SimulationResponse) -> bytes:
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer)
    c.drawString(100, 800, "Stirred Tank Heater Simulation Report")
    c.drawString(100, 780, f"Time points: {len(sim.time)}")
    c.drawString(100, 760, "(Plot and details omitted for brevity)")
    c.save()
    buffer.seek(0)
    return buffer.read()
