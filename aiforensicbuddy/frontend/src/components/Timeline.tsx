import type { MergedInterval } from "../types";
import { formatTime, labelColor } from "../labels";

interface TimelineProps {
  intervals: MergedInterval[];
  duration: number;
}

export default function Timeline({ intervals, duration }: TimelineProps) {
  if (duration <= 0) return null;

  return (
    <div className="timeline">
      <div className="timeline__track">
        {intervals.map((seg, i) => {
          const left = (seg.start / duration) * 100;
          const width = Math.max(((seg.end - seg.start) / duration) * 100, 0.4);
          const color = labelColor(seg.label);
          return (
            <div
              key={`${seg.start}-${i}`}
              className="timeline__segment"
              style={{ left: `${left}%`, width: `${width}%`, backgroundColor: color }}
              title={`${seg.label}: ${formatTime(seg.start)} – ${formatTime(seg.end)}`}
            />
          );
        })}
      </div>
      <div className="timeline__labels">
        <span>0:00</span>
        <span>{formatTime(duration)}</span>
      </div>
    </div>
  );
}
