import { useState } from "react";
import { analyzeVideo } from "./api";
import type { AnalysisResult } from "./types";
import DropZone from "./components/DropZone";
import Report from "./components/Report";

export default function App() {
  const [file, setFile] = useState<File | null>(null);
  const [chunkSize, setChunkSize] = useState(0.5);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<AnalysisResult | null>(null);
  const [progress, setProgress] = useState(0);

  const runAnalysis = async () => {
    if (!file) return;
    setError(null);
    setLoading(true);
    setProgress(12);

    const tick = window.setInterval(() => {
      setProgress((p) => Math.min(p + 4, 92));
    }, 400);

    try {
      const data = await analyzeVideo(file, chunkSize, true);
      setProgress(100);
      setResult(data);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Something went wrong");
    } finally {
      clearInterval(tick);
      setLoading(false);
    }
  };

  const reset = () => {
    setResult(null);
    setFile(null);
    setError(null);
    setProgress(0);
  };

  return (
    <div className="app">
      <div className="app__glow" aria-hidden />
      <header className="header">
        <div className="header__brand">
          <span className="header__logo" aria-hidden />
          <div>
            <h1>AiForensicbuddy</h1>
            <p>CCTV tamper detection · forensic analysis</p>
          </div>
        </div>
      </header>

      <main className="main">
        {!result ? (
          <div className="panel">
            <DropZone file={file} onFile={setFile} disabled={loading} />

            <div className="controls">
              <label className="control">
                <span>Chunk size (seconds)</span>
                <input
                  type="number"
                  min={0.1}
                  max={5}
                  step={0.1}
                  value={chunkSize}
                  disabled={loading}
                  onChange={(e) => setChunkSize(Number(e.target.value))}
                />
              </label>
              <button
                type="button"
                className="btn btn--lg"
                disabled={!file || loading}
                onClick={runAnalysis}
              >
                {loading ? "Analyzing…" : "Run forensic analysis"}
              </button>
            </div>

            {loading && (
              <div className="progress" role="status">
                <div className="progress__bar" style={{ width: `${progress}%` }} />
                <p>Extracting frames and running the random forest model…</p>
              </div>
            )}

            {error && (
              <div className="alert" role="alert">
                {error}
              </div>
            )}

            <p className="footnote">
              Reports show the model&apos;s second-best guess as the primary label and the top guess as secondary.
            </p>
          </div>
        ) : (
          <Report data={result} onReset={reset} />
        )}
      </main>

      <footer className="footer">
        <span>AiForensicbuddy</span>
        <span>Random Forest · OpenCV features</span>
      </footer>
    </div>
  );
}
