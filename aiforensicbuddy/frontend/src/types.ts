export interface MergedInterval {
  start: number;
  end: number;
  label: string;
}

export interface ChunkResult {
  start: number;
  end: number;
  timestamp: number;
  label: string;
  confidence?: number;
  second_label?: string | null;
  primary_label: string;
  secondary_label: string;
}

export interface AnalysisSummary {
  dominant_primary: string | null;
  chunk_count: number;
  duration_sec: number;
  tamper_segments: number;
}

export interface AnalysisResult {
  video: string;
  chunk_size: number;
  merged_intervals: MergedInterval[];
  chunks: ChunkResult[];
  summary: AnalysisSummary;
}
