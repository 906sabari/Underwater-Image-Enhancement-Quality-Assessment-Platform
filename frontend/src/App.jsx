import { useState, useEffect } from "react";
import axios from "axios";

import ImageUpload from "./components/ImageUpload";
import ImageComparison from "./components/ImageComparison";
import MetricsTable from "./components/MetricsTable";
import MetricsCharts from "./components/MetricsCharts";

import "./App.css";

const API_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:5000";

function App() {
  const [file, setFile] = useState(null);
  const [inputPreview, setInputPreview] = useState(null);
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  // free the blob url when the preview changes
  useEffect(() => {
    return () => {
      if (inputPreview) URL.revokeObjectURL(inputPreview);
    };
  }, [inputPreview]);

  const handleFileChange = (selected) => {
    if (!selected) return;

    if (!selected.type.startsWith("image/")) {
      setError("Please select a valid image.");
      return;
    }

    setFile(selected);
    setInputPreview(URL.createObjectURL(selected));
    setResults(null);
    setError("");
  };

  const handleProcess = async () => {
    if (!file) {
      setError("Please upload an image first.");
      return;
    }

    setLoading(true);
    setError("");
    setResults(null);

    try {
      const formData = new FormData();
      formData.append("image", file);

      const res = await axios.post(`${API_URL}/api/process`, formData);
      const data = res.data;

      if (data.status !== "success" || !data.inputMetrics || !data.algorithms) {
        throw new Error("Invalid response from backend.");
      }

      setResults(data);
    } catch (err) {
      setError(
        err.response?.data?.message ||
          err.response?.data?.error ||
          err.message ||
          "Unable to process image. Is the Flask server running?"
      );
    } finally {
      setLoading(false);
    }
  };

  const getImageUrl = (path) => {
    if (!path) return "";
    if (path.startsWith("http")) return path;
    return `${API_URL}${path.startsWith("/") ? "" : "/"}${path}`;
  };

  return (
    <div className="app">
      <nav className="navbar">
        <div className="brand">
          <span className="brand-icon">🌊</span>
          <div>
            <h2>OceanVision</h2>
            <p>Image Enhancement Platform</p>
          </div>
        </div>

        <div className="nav-status">
          <span className="status-dot"></span>
          Research Workspace
        </div>
      </nav>

      <main className="container">
        <section className="hero">
          <span className="eyebrow">UNDERWATER IMAGE ANALYSIS</span>
          <h1>
            Underwater Image
            <span> Enhancement & Analysis</span>
          </h1>
          <p>
            Enhance underwater images using multiple algorithms and compare
            their image quality metrics.
          </p>
        </section>

        <ImageUpload
          file={file}
          inputPreview={inputPreview}
          onFileChange={handleFileChange}
          onProcess={handleProcess}
          loading={loading}
        />

        {error && <div className="error-message">⚠️ {error}</div>}

        {results && (
          <>
            <section className="section">
              <div className="section-heading">
                <span className="eyebrow">01 / VISUAL ANALYSIS</span>
                <h2>Image Comparison</h2>
              </div>
              <ImageComparison
                inputPreview={inputPreview}
                algorithms={results.algorithms}
                getImageUrl={getImageUrl}
              />
            </section>

            <section className="section">
              <div className="section-heading">
                <span className="eyebrow">02 / NUMERICAL ANALYSIS</span>
                <h2>Quality Metrics</h2>
              </div>
              <MetricsTable
                inputMetrics={results.inputMetrics}
                algorithms={results.algorithms}
              />
            </section>

            <section className="section">
              <div className="section-heading">
                <span className="eyebrow">03 / DATA VISUALIZATION</span>
                <h2>Metric Comparison Charts</h2>
              </div>
              <MetricsCharts
                inputMetrics={results.inputMetrics}
                algorithms={results.algorithms}
              />
            </section>
          </>
        )}

        {!results && !loading && (
          <div className="empty-state">
            <div className="empty-icon">🖼️</div>
            <h3>Your analysis will appear here</h3>
            <p>Upload an underwater image and click Run Enhancement.</p>
          </div>
        )}

        {loading && (
          <div className="loading-state">
            <div className="spinner"></div>
            <h3>Processing your image...</h3>
            <p>Running the algorithms and calculating metrics.</p>
          </div>
        )}
      </main>

      <footer>OceanVision — Underwater Image Quality Analysis</footer>
    </div>
  );
}

export default App;