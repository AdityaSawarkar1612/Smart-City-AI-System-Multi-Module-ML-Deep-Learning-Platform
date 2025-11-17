import { useState } from "react";

export default function Routing() {
  const [start, setStart] = useState("");
  const [end, setEnd] = useState("");
  const [result, setResult] = useState(null);

  async function getRoute() {
    const res = await fetch("http://127.0.0.1:8000/routing/route", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ start, end }),
    });

    const data = await res.json();
    setResult(data);
  }

  return (
    <div style={{ padding: "20px" }}>
      <h2>Routing</h2>

      <input
        type="text"
        placeholder="Start Location"
        value={start}
        onChange={(e) => setStart(e.target.value)}
      />
      <br /><br />

      <input
        type="text"
        placeholder="End Location"
        value={end}
        onChange={(e) => setEnd(e.target.value)}
      />
      <br /><br />

      <button onClick={getRoute}>Get Route</button>

      {result && (
        <div>
          <h3>Shortest Route:</h3>
          <pre>{JSON.stringify(result, null, 2)}</pre>
        </div>
      )}
    </div>
  );
}
