import { useEffect, useState } from "react";

function History() {
  const [history, setHistory] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/history/", {
      headers: {
        "Authorization": "Basic " + btoa("admin:admin123"),
      },
    })
      .then((res) => res.json())
      .then((data) => setHistory(data));
  }, []);

  return (
    <div>
      <h3>Upload History</h3>
      <ul>
        {history.map((item, index) => (
          <li key={index}>
            {item.file_name} — {item.total_equipment}
          </li>
        ))}
      </ul>
    </div>
  );
}

export default History;