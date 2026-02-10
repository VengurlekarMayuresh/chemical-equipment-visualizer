import { useState, useMemo } from "react";
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Tooltip,
  Legend,
} from "chart.js";
import { Bar } from "react-chartjs-2";
import EquipmentScatterPlot from "./EquipmentScatterPlot";
import analyzeDynamicComparison from "./analyzeDynamicComparison";
ChartJS.register(CategoryScale, LinearScale, BarElement, Tooltip, Legend);

// Fixed metric colors
const METRIC_COLORS = {
  flowrate: "#3B82F6",
  pressure: "#F59E0B",
  temperature: "#EF4444",
};

// Palette for equipment comparison
const EQUIPMENT_COLORS = [
  "#2563EB",
  "#16A34A",
  "#DC2626",
  "#7C3AED",
  "#0EA5E9",
  "#D97706",
];

export default function DynamicComparisonChart({ equipment, setShowReport }) {
  const types = [...new Set(equipment.map((e) => e.type))];

  const [selectedType, setSelectedType] = useState(types[0] || "");
  const [metric, setMetric] = useState("flowrate");

  // -----------------------------
  // FILTERED DATA
  // -----------------------------
  const filtered = useMemo(
    () => equipment.filter((e) => e.type === selectedType),
    [equipment, selectedType],
  );

  // -----------------------------
  // CHART DATA
  // -----------------------------
  const chartData = useMemo(() => {
    if (!filtered.length) return null;

    // SINGLE METRIC
    if (metric !== "all") {
      return {
        labels: filtered.map((e) => e.name),
        datasets: [
          {
            label: metric.toUpperCase(),
            data: filtered.map((e) => e[metric]),
            backgroundColor: filtered.map(
              (_, i) => EQUIPMENT_COLORS[i % EQUIPMENT_COLORS.length],
            ),
          },
        ],
      };
    }

    // ALL METRICS
    return {
      labels: filtered.map((e) => e.name),
      datasets: [
        {
          label: "Flowrate",
          data: filtered.map((e) => e.flowrate),
          backgroundColor: METRIC_COLORS.flowrate,
        },
        {
          label: "Pressure",
          data: filtered.map((e) => e.pressure),
          backgroundColor: METRIC_COLORS.pressure,
        },
        {
          label: "Temperature",
          data: filtered.map((e) => e.temperature),
          backgroundColor: METRIC_COLORS.temperature,
        },
      ],
    };
  }, [filtered, metric]);

  // -----------------------------
  // ANALYSIS TEXT
  // -----------------------------

  const options = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: { position: "top" },
      tooltip: {
        callbacks: {
          title: (items) => items[0].label,
          label: (ctx) => `${ctx.dataset.label}: ${ctx.parsed.y}`,
        },
      },
    },
    scales: {
      y: { beginAtZero: true },
      x: { grid: { display: false } },
    },
  };

  const analysis = analyzeDynamicComparison(filtered, metric, selectedType);

  return (
    <>
      <div className="bg-white rounded-xl shadow p-4 sm:p-6">
        <h2 className="text-lg font-semibold text-primary mb-4">
          Dynamic Equipment Comparison
        </h2>

        {/* CONTROLS */}
        <div className="flex flex-wrap gap-4 mb-6">
          {/* TYPE SELECT */}
          <select
            value={selectedType}
            onChange={(e) => setSelectedType(e.target.value)}
            className="border rounded-lg px-3 py-2 text-sm"
          >
            {types.map((type) => (
              <option key={type} value={type}>
                {type}
              </option>
            ))}
          </select>

          {/* METRIC SELECT */}
          <div className="flex flex-wrap gap-3 text-sm">
            {["flowrate", "pressure", "temperature"].map((m) => (
              <label key={m} className="flex items-center gap-1 cursor-pointer">
                <input
                  type="radio"
                  checked={metric === m}
                  onChange={() => setMetric(m)}
                />
                {m.toUpperCase()}
              </label>
            ))}
          </div>
        </div>

        {/* BAR CHART */}
        <div className="relative h-[280px] sm:h-[340px] md:h-[400px]">
          {chartData && <Bar data={chartData} options={options} />}
        </div>
        <div className="bg-white rounded-xl shadow p-4 sm:p-6"></div>
        {/* <p className="mt-4 text-sm text-gray-600">{analysisText}</p> */}

        {metric !== "all" && filtered.length > 0 && (
          <div className="mt-6">
            <EquipmentScatterPlot
              title={`${selectedType} – ${metric.toUpperCase()} Scatter`}
              equipment={filtered}
              metric={metric}
            />
          </div>
        )}

        {/* ANALYSIS */}
        {analysis && (
          <div className="mt-6 bg-white border border-slate-200 rounded-2xl shadow-sm overflow-hidden">
            {/* HEADER */}
            <div className="bg-slate-50 border-b border-slate-200 px-5 py-4">
              <h3 className="text-sm font-bold text-slate-800 flex items-center gap-2">
                <span className="h-2 w-2 rounded-full bg-indigo-500"></span>
                Analysis Summary
              </h3>
             
              <p className="text-[11px] uppercase tracking-wider text-slate-500 font-medium mt-1">
                {analysis.count} {analysis.type}s analysed •{" "}
                <span className="text-slate-700">{analysis.metric}</span>
              </p>
            </div>

            <div className="p-5 space-y-6">
              {/* STATS CARDS */}
              <div className="grid grid-cols-3 gap-3">
                {[
                  {
                    label: "Min",
                    value: analysis.stats.min,
                    color: "text-blue-600",
                  },
                  {
                    label: "Avg",
                    value: analysis.stats.avg,
                    color: "text-indigo-600",
                  },
                  {
                    label: "Max",
                    value: analysis.stats.max,
                    color: "text-rose-600",
                  },
                ].map((stat) => (
                  <div
                    key={stat.label}
                    className="bg-slate-50 rounded-xl p-3 border border-slate-100"
                  >
                    <span className="text-[10px] font-bold uppercase text-slate-400 block mb-1">
                      {stat.label}
                    </span>
                    <div
                      className={`text-lg font-bold tracking-tight ${stat.color}`}
                    >
                      {typeof stat.value === "number"
                        ? stat.value.toFixed(2)
                        : stat.value}
                    </div>
                  </div>
                ))}
              </div>

              {/* DISTRIBUTION SECTION */}
              <div>
                <h4 className="text-xs font-bold text-slate-700 mb-3 flex justify-between">
                  Range Distribution
                  <span className="font-normal text-slate-400">Frequency</span>
                </h4>
                <div className="space-y-3">
                  {analysis.ranges.map((r, i) => {
                    const percentage = (r.count / analysis.count) * 100;
                    return (
                      <div key={i} className="space-y-1">
                        <div className="flex justify-between text-xs font-medium text-slate-600">
                          <span>{r.label}</span>
                          <span>{r.count} units</span>
                        </div>
                        <div className="h-1.5 w-full bg-slate-100 rounded-full overflow-hidden">
                          <div
                            className="h-full bg-indigo-400 rounded-full"
                            style={{ width: `${percentage}%` }}
                          />
                        </div>
                      </div>
                    );
                  })}
                </div>
              </div>

              {/* OUTLIERS SECTION */}
              <div className="pt-4 border-t border-slate-100">
                <div className="flex items-center justify-between mb-3">
                  <h4 className="text-xs font-bold text-slate-700">
                    Outlier Detection
                  </h4>
                  <span className="text-[10px] px-2 py-0.5 bg-slate-100 text-slate-500 rounded-md font-mono">
                    IQR Threshold: {analysis.thresholds.lower.toFixed(1)} -{" "}
                    {analysis.thresholds.upper.toFixed(1)}
                  </span>
                </div>

                {analysis.outliers.length === 0 ? (
                  <div className="flex items-center gap-2 text-xs text-emerald-600 bg-emerald-50 p-3 rounded-lg border border-emerald-100">
                    <svg
                      className="w-4 h-4"
                      fill="none"
                      viewBox="0 0 24 24"
                      stroke="currentColor"
                    >
                      <path
                        strokeLinecap="round"
                        strokeLinejoin="round"
                        strokeWidth={2}
                        d="M5 13l4 4L19 7"
                      />
                    </svg>
                    All equipment operating within expected parameters.
                  </div>
                ) : (
                  <div className="grid grid-cols-1 gap-2">
                    {analysis.outliers.map((o) => (
                      <div
                        key={o.name}
                        className="flex justify-between items-center p-2.5 bg-rose-50 border border-rose-100 rounded-lg text-xs"
                      >
                        <span className="font-semibold text-rose-900">
                          {o.name}
                        </span>
                        <span className="font-mono font-bold text-rose-600 bg-white px-2 py-0.5 rounded shadow-sm">
                          {o[metric]}
                        </span>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>
          </div>
        )}
      </div>
    </>
  );
}
