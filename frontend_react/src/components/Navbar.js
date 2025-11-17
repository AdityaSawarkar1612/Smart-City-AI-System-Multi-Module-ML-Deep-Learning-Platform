import { Link } from "react-router-dom";
import "./Navbar.css";

export default function Navbar() {
  return (
    <nav
      style={{
        background: "#222",
        padding: "15px",
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        color: "white",
      }}
    >
      <h2>Smart City AI</h2>

      <ul style={{ display: "flex", gap: "20px", listStyle: "none", margin: 0 }}>
        <li><Link to="/" style={{ color: "white" }}>Home</Link></li>
        <li><Link to="/air" style={{ color: "white" }}>Air Quality</Link></li>
        <li><Link to="/traffic" style={{ color: "white" }}>Traffic</Link></li>
        <li><Link to="/route" style={{ color: "white" }}>Routing</Link></li>
        <li><Link to="/anomaly" style={{ color: "white" }}>CCTV</Link></li>
      </ul>
    </nav>
  );
}
