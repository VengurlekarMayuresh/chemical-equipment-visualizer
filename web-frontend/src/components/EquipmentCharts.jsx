import { Bar } from "react-chartjs-2";

function EquipmentCharts({ data }) {
  if (!data) return null;

  const labels = data.equipment_ordered.map(e => e.name);

  const make = (label, key) => ({
    labels,
    datasets: [{
      label,
      data: data.equipment_ordered.map(e => e[key]),
    }]
  });

  return (
    <>
      <h3>Equipment-wise Trends</h3>
      <Bar data={make("Flowrate", "flowrate")} />
      <Bar data={make("Pressure", "pressure")} />
      <Bar data={make("Temperature", "temperature")} />
    </>
  );
}

export default EquipmentCharts;