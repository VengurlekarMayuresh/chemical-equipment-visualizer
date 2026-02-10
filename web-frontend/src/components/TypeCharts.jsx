import { Bar } from "react-chartjs-2";

function TypeCharts({ data }) {
  if (!data) return null;

  const types = Object.keys(data.type_analysis);

  const make = (label, key) => ({
    labels: types,
    datasets: [{
      label,
      data: types.map(t => data.type_analysis[t][key]),
    }]
  });

  return (
    <>
      <h3>Type-wise Averages</h3>
      <Bar data={make("Avg Flowrate", "avg_flowrate")} />
      <Bar data={make("Avg Pressure", "avg_pressure")} />
      <Bar data={make("Avg Temperature", "avg_temperature")} />
    </>
  );
}

export default TypeCharts;