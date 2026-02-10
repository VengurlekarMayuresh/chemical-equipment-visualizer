import Plot from "react-plotly.js";

export default function EquipmentScatterPlot({
  title,
  equipment,
  metric,
}) {
  if (!equipment || equipment.length === 0) return null;

  const values = equipment.map(e => e[metric]);

  // -------- OUTLIER LOGIC (IQR) --------
  const sorted = [...values].sort((a, b) => a - b);
  const q1 = sorted[Math.floor(sorted.length * 0.25)];
  const q3 = sorted[Math.floor(sorted.length * 0.75)];
  const iqr = q3 - q1;

  const lower = q1 - 1.5 * iqr;
  const upper = q3 + 1.5 * iqr;

  const normal = equipment.filter(
    e => e[metric] >= lower && e[metric] <= upper
  );
  const outliers = equipment.filter(
    e => e[metric] < lower || e[metric] > upper
  );




  return (
    <div className="bg-white rounded-xl shadow p-4 sm:p-6">
      <h3 className="text-sm font-semibold mb-2">{title}</h3>

      <Plot
        data={[
          {
            x: normal.map((_, i) => i),
            y: normal.map(e => e[metric]),
            mode: "markers",
            type: "scatter",
            name: "Normal",
            marker: { color: "#3B82F6", size: 6 },
            text: normal.map(e => e.name),
          },
          {
            x: outliers.map((_, i) => i),
            y: outliers.map(e => e[metric]),
            mode: "markers",
            type: "scatter",
            name: "Outliers",
            marker: { color: "#EF4444", size: 8 },
            text: outliers.map(e => e.name),
          },
        ]}
        layout={{
          height: 260,
          margin: { t: 10, l: 50, r: 20, b: 40 },
          showlegend: true,
          xaxis: {
            title: "Equipment Index",
            showgrid: false,
          },
          yaxis: {
            title: metric.toUpperCase(),
            zeroline: false,
          },
          paper_bgcolor: "white",
          plot_bgcolor: "white",
        }}
        config={{ displayModeBar: false }}
        style={{ width: "100%" }}
      />

      {/* ANALYSIS */}
      {/* <p className="mt-2 text-xs text-gray-600">
        {outliers.length === 0
          ? `All equipment operate within a stable ${metric} range with no significant outliers.`
          : `${outliers.length} equipment unit(s) (${outliers
              .map(e => e.name)
              .join(", ")}) show abnormal ${metric} values and may require investigation.`}
      </p> */}
    </div>
  );
}

