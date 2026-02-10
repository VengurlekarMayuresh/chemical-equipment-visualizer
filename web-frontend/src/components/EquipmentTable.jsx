function EquipmentTable({ data }) {
  if (!data) return null;

  return (
    <>
      <h3>Equipment Table</h3>
      <table border="1" cellPadding="6">
        <thead>
          <tr>
            <th>Name</th>
            <th>Type</th>
            <th>Flowrate</th>
            <th>Pressure</th>
            <th>Temperature</th>
          </tr>
        </thead>
        <tbody>
          {data.equipment_ordered.map((e, i) => (
            <tr key={i}>
              <td>{e.name}</td>
              <td>{e.type}</td>
              <td>{e.flowrate}</td>
              <td>{e.pressure}</td>
              <td>{e.temperature}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </>
  );
}

export default EquipmentTable;
