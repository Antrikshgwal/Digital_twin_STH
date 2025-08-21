"use client";
import { useState } from "react";

export interface SimulationParams {
    Ti: number;
    Q: number;
    F: number;
    V: number;
    rhoCp: number;
    T0: number;
    duration: number;
    timestep: number;
}

interface Props {
    onSimulate: (params: SimulationParams) => void;
    loading?: boolean;
}

export default function SimulationForm({ onSimulate, loading }: Props) {
    const [params, setParams] = useState<SimulationParams>({
        Ti: 25,
        Q: 10,
        F: 5,
        V: 100,
        rhoCp: 1,
        T0: 20,
        duration: 20,
        timestep: 0.5,
    });

    function handleChange(e: React.ChangeEvent<HTMLInputElement>) {
        const { name, value } = e.target;
        setParams((prev) => ({ ...prev, [name]: parseFloat(value) }));
    }

    function handleSubmit(e: React.FormEvent) {
        e.preventDefault();
        onSimulate(params);
    }

    return (
        <form onSubmit={handleSubmit} className="space-y-4">
            <div className="grid grid-cols-2 gap-4">
                <label>
                    Inlet Temp (°C)
                    <input type="number" name="Ti" value={params.Ti} onChange={handleChange} className="input input-bordered w-full" step="0.1" />
                </label>
                <label>
                    Heater Power (kW)
                    <input type="number" name="Q" value={params.Q} onChange={handleChange} className="input input-bordered w-full" step="0.1" />
                </label>
                <label>
                    Flow Rate (L/min)
                    <input type="number" name="F" value={params.F} onChange={handleChange} className="input input-bordered w-full" step="0.1" />
                </label>
                <label>
                    Tank Volume (L)
                    <input type="number" name="V" value={params.V} onChange={handleChange} className="input input-bordered w-full" step="0.1" />
                </label>
                <label>
                    Specific Heat (kcal/L°C)
                    <input type="number" name="rhoCp" value={params.rhoCp} onChange={handleChange} className="input input-bordered w-full" step="0.01" />
                </label>
                <label>
                    Initial Temp (°C)
                    <input type="number" name="T0" value={params.T0} onChange={handleChange} className="input input-bordered w-full" step="0.1" />
                </label>
                <label>
                    Duration (min)
                    <input type="number" name="duration" value={params.duration} onChange={handleChange} className="input input-bordered w-full" step="0.1" />
                </label>
                <label>
                    Timestep (min)
                    <input type="number" name="timestep" value={params.timestep} onChange={handleChange} className="input input-bordered w-full" step="0.01" />
                </label>
            </div>
            <button type="submit" className="btn btn-primary w-full" disabled={loading}>
                {loading ? "Simulating..." : "Start Simulation"}
            </button>
        </form>
    );
}
