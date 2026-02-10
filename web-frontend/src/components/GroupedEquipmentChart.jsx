import { Bar } from "react-chartjs-2";

function GroupedEquipmentChart({ data }) {
  if (!data) return null;

  const labels = data.equipment_ordered.map(e => e.name);

  return (
    <>
      <h3>Multi‑Metric Comparison</h3>
      <Bar
        data={{
          labels,
          datasets: [
            {
              label: "Flowrate",
              data: data.equipment_ordered.map(e => e.flowrate),
            },
            {
              label: "Pressure",
              data: data.equipment_ordered.map(e => e.pressure),
            },
            {
              label: "Temperature",
              data: data.equipment_ordered.map(e => e.temperature),
            },
          ],
        }}
      />
    </>
  );
}

export default GroupedEquipmentChart;