import type { AnalysisResult } from "../types";
import { buildReportText } from "../api";
import { formatTime, labelColor } from "../labels";
import Timeline from "./Timeline";

interface ReportProps {
  data: AnalysisResult;
  onReset: () => void;
}

export default function Report({ data, onReset }: ReportProps) {
  const { summary, merged_intervals, chunks } = data;

  const downloadTxt = () => {
    const blob = new Blob([buildReportText(data)], { type: "text/plain" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `${data.video.replace(/\.[^.]+$/, "")}_tamper_report.txt`;
    a.click();
    URL.revokeObjectURL(url);
  };

  return (
    <section className="report">
      <header className="report__header">
        <div>
          <h2>Forensic Report</h2>
          <p className="report__meta">
            {data.video} · {summary.chunk_count} chunks · {formatTime(summary.duration_sec)} total
          </p>
        </div>
        <div className="report__actions">
          <button type="button" className="btn btn--ghost" onClick={onReset}>
            New analysis
          </button>
          <button type="button" className="btn" onClick={downloadTxt}>
            Download .txt
          </button>
        </div>
      </header>

      <div className="report__stats">
        <StatCard label="Primary finding" value={summary.dominant_primary ?? "—"} accent />
        <StatCard label="Tamper segments" value={String(summary.tamper_segments)} />
        <StatCard label="Chunk size" value={`${data.chunk_size}s`} />
        <StatCard label="Duration" value={formatTime(summary.duration_sec)} />
      </div>

      <div className="card">
        <h3>Timeline</h3>
        <p className="card__sub">Merged intervals (primary guess shown first)</p>
        <Timeline intervals={merged_intervals} duration={summary.duration_sec} />
        <ul className="legend">
          {[...new Set(merged_intervals.map((m) => m.label))].map((label) => (
            <li key={label}>
              <span className="legend__dot" style={{ background: labelColor(label) }} />
              {label}
            </li>
          ))}
        </ul>
      </div>

      <div className="card">
        <h3>Merged intervals</h3>
        <div className="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Start</th>
                <th>End</th>
                <th>Primary label</th>
              </tr>
            </thead>
            <tbody>
              {merged_intervals.map((m, i) => (
                <tr key={i}>
                  <td className="mono">{m.start.toFixed(2)}</td>
                  <td className="mono">{m.end.toFixed(2)}</td>
                  <td>
                    <span className="badge" style={{ borderColor: labelColor(m.label), color: labelColor(m.label) }}>
                      {m.label}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      <div className="card">
        <h3>Detailed chunks</h3>
        <p className="card__sub">
          Primary = model&apos;s 2nd-best guess · Secondary = model&apos;s top guess · Confidence applies to top guess
        </p>
        <div className="table-wrap table-wrap--scroll">
          <table>
            <thead>
              <tr>
                <th>Start</th>
                <th>End</th>
                <th>Mid</th>
                <th>Primary</th>
                <th>Conf.</th>
                <th>Secondary</th>
              </tr>
            </thead>
            <tbody>
              {chunks.map((c, i) => (
                <tr key={i}>
                  <td className="mono">{c.start.toFixed(2)}</td>
                  <td className="mono">{c.end.toFixed(2)}</td>
                  <td className="mono">{c.timestamp.toFixed(2)}</td>
                  <td>
                    <span className="badge" style={{ borderColor: labelColor(c.primary_label), color: labelColor(c.primary_label) }}>
                      {c.primary_label}
                    </span>
                  </td>
                  <td className="mono">{c.confidence != null ? `${c.confidence}%` : "—"}</td>
                  <td>
                    <span className="badge badge--muted">{c.secondary_label}</span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </section>
  );
}

function StatCard({
  label,
  value,
  accent,
}: {
  label: string;
  value: string;
  accent?: boolean;
}) {
  return (
    <div className={`stat ${accent ? "stat--accent" : ""}`}>
      <span className="stat__label">{label}</span>
      <span className="stat__value">{value}</span>
    </div>
  );
}
