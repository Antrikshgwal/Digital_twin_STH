"use client";
import { useState } from "react";
import SimulationForm, { SimulationParams } from "../components/SimulationForm";
import SimulationPlot from "../components/SimulationPlot";

interface SimResult {
    time: number[];
    temperature: number[];
}

export default function Home() {
    const [result, setResult] = useState<SimResult | null>(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState<string | null>(null);

    async function handleSimulate(params: SimulationParams) {
        setLoading(true);
        setError(null);
        setResult(null);
        try {
            const res = await fetch("http://localhost:8000/api/simulate", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(params),
            });
            if (!res.ok) throw new Error("Simulation failed");
            const data = await res.json();
            setResult(data);
        } catch (e: any) {
            setError(e.message || "Unknown error");
        } finally {
            setLoading(false);
        }
    }

    return (
        <main className="flex flex-col items-center justify-center min-h-screen p-4">
            <h1 className="text-3xl font-bold mb-4">Stirred Tank Heater Digital Twin</h1>
            <div className="w-full max-w-xl bg-card p-6 rounded-lg shadow">
                <SimulationForm onSimulate={handleSimulate} loading={loading} />
                {error && <p className="text-red-500 mt-4">{error}</p>}
                {result && (
                    <div className="mt-8">
                        <SimulationPlot time={result.time} temperature={result.temperature} />
                    </div>
                )}
            </div>
        </main>
    );
}
