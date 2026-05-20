import { useCallback, useState } from "react";

interface DropZoneProps {
  file: File | null;
  onFile: (file: File | null) => void;
  disabled?: boolean;
}

export default function DropZone({ file, onFile, disabled }: DropZoneProps) {
  const [dragOver, setDragOver] = useState(false);

  const handleDrop = useCallback(
    (e: React.DragEvent) => {
      e.preventDefault();
      setDragOver(false);
      if (disabled) return;
      const dropped = e.dataTransfer.files[0];
      if (dropped?.type.startsWith("video/") || dropped?.name.match(/\.(mp4|avi|mov|mkv|webm|m4v)$/i)) {
        onFile(dropped);
      }
    },
    [disabled, onFile]
  );

  return (
    <div
      className={`dropzone ${dragOver ? "dropzone--active" : ""} ${disabled ? "dropzone--disabled" : ""}`}
      onDragOver={(e) => {
        e.preventDefault();
        if (!disabled) setDragOver(true);
      }}
      onDragLeave={() => setDragOver(false)}
      onDrop={handleDrop}
    >
      <input
        type="file"
        accept="video/*,.mp4,.avi,.mov,.mkv,.webm,.m4v"
        disabled={disabled}
        onChange={(e) => onFile(e.target.files?.[0] ?? null)}
        id="video-input"
        hidden
      />
      <label htmlFor="video-input" className="dropzone__inner">
        <div className="dropzone__icon" aria-hidden>
          <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5">
            <path d="M12 16V4m0 0L8 8m4-4 4 4" strokeLinecap="round" strokeLinejoin="round" />
            <path d="M4 14v4a2 2 0 002 2h12a2 2 0 002-2v-4" strokeLinecap="round" />
          </svg>
        </div>
        {file ? (
          <>
            <p className="dropzone__title">{file.name}</p>
            <p className="dropzone__hint">{(file.size / (1024 * 1024)).toFixed(2)} MB — click or drop to replace</p>
          </>
        ) : (
          <>
            <p className="dropzone__title">Drag & drop your CCTV video</p>
            <p className="dropzone__hint">MP4, AVI, MOV, MKV, WebM — up to 500 MB</p>
          </>
        )}
      </label>
    </div>
  );
}
