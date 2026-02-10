import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Tooltip,
  Legend,
} from "chart.js";
import { Bar } from "react-chartjs-2";

ChartJS.register(CategoryScale, LinearScale, BarElement, Tooltip, Legend);

export default function TypeWiseAverageChart({ data }) {
  const types = Object.keys(data);

  const flowrateData = types.map(t => data[t].flowrate.avg);
  const pressureData = types.map(t => data[t].pressure.avg);
  const temperatureData = types.map(t => data[t].temperature.avg);

  const chartData = {
    labels: types,
    datasets: [
      {
        label: "Flowrate",
        data: flowrateData,
        backgroundColor: "#3B82F6",
        meta: types.map(t => data[t].flowrate.count),
      },
      {
        label: "Pressure",
        data: pressureData,
        backgroundColor: "#F59E0B",
        meta: types.map(t => data[t].pressure.count),
      },
      {
        label: "Temperature",
        data: temperatureData,
        backgroundColor: "#EF4444",
        meta: types.map(t => data[t].temperature.count),
      },
    ],
  };

  const options = {
    responsive: true,
    maintainAspectRatio: false,
    interaction: {
      mode: "index",
      intersect: false,
    },
   plugins: {
  tooltip: {
    callbacks: {
      // 🔥 TITLE: show type + n ONCE
      title: function (tooltipItems) {
        const type = tooltipItems[0].label;
        const count =
          tooltipItems[0].dataset.meta[tooltipItems[0].dataIndex];

        return `${type} (n = ${count})`;
      },

      // 🔥 BODY: only metric + value
      label: function (context) {
        const value = context.parsed.y;
        return `${context.dataset.label}: ${value}`;
      },
    },
  },
},
    scales: {
      y: {
        beginAtZero: true,
        grid: { color: "#E5E7EB" },
      },
      x: {
        grid: { display: false },
      },
    },
  };

  return (
    <div className="relative w-full h-[280px] sm:h-[340px] md:h-[400px]">
      <Bar data={chartData} options={options} />
    </div>
  );
}