import type { AnalysisResult } from "./types";

const API_BASE = import.meta.env.VITE_API_URL ?? "";

export async function analyzeVideo(
  file: File,
  chunkSize: number,
  parallel: boolean
): Promise<AnalysisResult> {
  const form = new FormData();
  form.append("video", file);
  form.append("chunk", String(chunkSize));
  form.append("parallel", String(parallel));

  const res = await fetch(`${API_BASE}/api/analyze`, {
    method: "POST",
    body: form,
  });

  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(
      typeof err.detail === "string" ? err.detail : "Analysis failed"
    );
  }

  return res.json();
}

export function buildReportText(data: AnalysisResult): string {
  const lines: string[] = [
    `Video: ${data.video}`,
    `Chunk size: ${data.chunk_size}`,
    "",
    "Merged intervals:",
  ];

  for (const m of data.merged_intervals) {
    lines.push(`${m.start.toFixed(2)}, ${m.end.toFixed(2)}, ${m.label}`);
  }

  lines.push("", "Detailed chunks:");
  for (const c of data.chunks) {
    let line = `${c.start.toFixed(2)}, ${c.end.toFixed(2)}, ${c.timestamp.toFixed(2)}, ${c.primary_label}`;
    if (c.confidence != null) {
      line += `, conf=${c.confidence}%, second=${c.secondary_label}`;
    }
    lines.push(line);
  }

  return lines.join("\n");
}
