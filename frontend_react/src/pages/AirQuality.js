import { useState } from "react";

export default function AirQuality() {
  const [pm25, setPm25] = useState("");
  const [pm10, setPm10] = useState("");
  const [result, setResult] = useState(null);

  async function predictAQ() {
    const res = await fetch("http://127.0.0.1:8000/air/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        pm25: Number(pm25),
        pm10: Number(pm10),
      }),
    });

    const data = await res.json();
    setResult(data);
  }

  return (
    <div style={{ padding: "20px" }}>
      <h2>Air Quality Prediction</h2>

      <input
        type="number"
        placeholder="PM2.5"
        value={pm25}
        onChange={(e) => setPm25(e.target.value)}
      /><br /><br />

      <input
        type="number"
        placeholder="PM10"
        value={pm10}
        onChange={(e) => setPm10(e.target.value)}
      /><br /><br />

      <button onClick={predictAQ}>Predict</button>

      {result && (
        <div>
          <h3>Result:</h3>
          <p>Air Quality Index: {result.aqi}</p>
          <p>Category: {result.category}</p>
        </div>
      )}
    </div>
  );
}
