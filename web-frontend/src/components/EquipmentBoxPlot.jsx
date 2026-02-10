import Plot from "react-plotly.js";

export default function EquipmentBoxPlot({ title, values, metric }) {
  if (!Array.isArray(values) || values.length < 4) {
    return (
      <div className="bg-white rounded-xl shadow p-4 text-sm text-gray-500">
        Not enough data to show distribution
      </div>
    );
  }

  return (
    <div className="bg-white rounded-xl shadow p-4 sm:p-6">
      <h3 className="text-sm font-semibold text-gray-800 mb-3">{title}</h3>

      <Plot
        data={[
          {
            y: values,
            type: "box",
            name: "", // Removes the default "trace 0" label
            boxpoints: "outliers",
            jitter: 0.3,
            pointpos: -1.8, // Offsets points so they don't overlap the box
            marker: {
              color: "#6366F1", // Indigo for a modern look
              size: 4,
            },
            line: {
              width: 1.5,
              color: "#312E81",
            },
            fillcolor: "rgba(99, 102, 241, 0.1)",
          },
        ]}
        layout={{
          height: 300, 
          autosize: true,
          margin: { t: 10, l: 50, r: 20, b: 40 },
          // --- THE FIX ---
          xaxis: {
            showgrid: false,
            zeroline: false,
            showticklabels: false,
            range: [-1, 1], // Locks the "zoom" so the box stays centered and thin
          },
          yaxis: {
            title: {
              text: metric.toUpperCase(),
              font: { size: 11, color: "#6B7280" },
            },
            gridcolor: "#F3F4F6",
            zeroline: false,
            tickfont: { size: 10, color: "#9CA3AF" },
          },
          paper_bgcolor: "white",
          plot_bgcolor: "white",
          showlegend: false,
        }}
        style={{ width: "100%" }}
        config={{ 
          displayModeBar: false,
          responsive: true 
        }}
      />
    </div>
  );
}