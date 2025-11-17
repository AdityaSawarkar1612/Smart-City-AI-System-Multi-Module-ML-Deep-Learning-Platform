import { useState } from "react";

export default function Traffic() {
  const [vehicles, setVehicles] = useState("");
  const [result, setResult] = useState(null);

  async function predictTraffic() {
    const res = await fetch("http://127.0.0.1:8000/traffic/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        vehicles: Number(vehicles),
      }),
    });

    const data = await res.json();
    setResult(data);
  }

  return (
    <div style={{ padding: "20px" }}>
      <h2>Traffic Prediction</h2>

      <input
        type="number"
        placeholder="Vehicles Count"
        value={vehicles}
        onChange={(e) => setVehicles(e.target.value)}
      /><br /><br />

      <button onClick={predictTraffic}>Predict</button>

      {result && (
        <div>
          <h3>Prediction:</h3>
          <p>Traffic Level: {result.level}</p>
        </div>
      )}
    </div>
  );
}
