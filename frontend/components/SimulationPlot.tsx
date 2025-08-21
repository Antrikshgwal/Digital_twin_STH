import dynamic from "next/dynamic";
import type { FC } from "react";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });

interface Props {
    time: number[];
    temperature: number[];
}

const SimulationPlot: FC<Props> = ({ time, temperature }) => {
    return (
        <Plot
            data={[
                {
                    x: time,
                    y: temperature,
                    type: "scatter",
                    mode: "lines+markers",
                    marker: { color: "#2563eb" },
                    name: "Temperature (°C)",
                },
            ]}
            layout={{
                title: "Tank Temperature vs. Time",
                xaxis: { title: "Time (min)" },
                yaxis: { title: "Temperature (°C)" },
                autosize: true,
                paper_bgcolor: "#18181b",
                plot_bgcolor: "#18181b",
                font: { color: "#f4f4f5" },
            }}
            useResizeHandler
            style={{ width: "100%", height: "350px" }}
            config={{ responsive: true }}
        />
    );
};

export default SimulationPlot;
