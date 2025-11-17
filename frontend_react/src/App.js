import { BrowserRouter, Routes, Route } from "react-router-dom";
import Navbar from "./components/Navbar";

import Home from "./pages/Home";
import AirQuality from "./pages/AirQuality";
import Traffic from "./pages/Traffic";
import Routing from "./pages/Routing";
import Anomaly from "./pages/Anomaly";



export default function App() {
  return (
    <BrowserRouter>
      <Navbar />
      <div style={{ padding: "20px" }}>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/air" element={<AirQuality />} />
          <Route path="/traffic" element={<Traffic />} />
          <Route path="/route" element={<Routing />} />
          <Route path="/anomaly" element={<Anomaly />} />
        </Routes>
      </div>
    </BrowserRouter>
  );
}
