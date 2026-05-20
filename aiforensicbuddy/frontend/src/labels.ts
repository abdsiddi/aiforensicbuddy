const LABEL_COLORS: Record<string, string> = {
  normal: "#22c55e",
  blinded: "#f59e0b",
  blur: "#8b5cf6",
  cut: "#ef4444",
  freeze: "#06b6d4",
  covered: "#ec4899",
  rotation: "#3b82f6",
};

export function labelColor(label: string): string {
  return LABEL_COLORS[label.toLowerCase()] ?? "#94a3b8";
}

export function formatTime(sec: number): string {
  const m = Math.floor(sec / 60);
  const s = sec % 60;
  return m > 0 ? `${m}:${s.toFixed(2).padStart(5, "0")}` : `${s.toFixed(2)}s`;
}
