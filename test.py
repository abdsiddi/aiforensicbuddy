
# CCTV AI Dashboard – Tkinter + Drag & Drop (fully working)
# pip install tkinterdnd2   (only once)

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from tkinterdnd2 import DND_FILES, TkinterDnD
import threading
import time

class TkinterDashboard:
    def __init__(self):
        self.root = TkinterDnD.Tk()
        self.root.title("CCTV AI - Temper.ai")
        self.root.geometry("900x650")
        self.root.minsize(800, 600)

        # Background canvas with nice gradient
        self.canvas = tk.Canvas(self.root, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.draw_gradient()

        # Title
        title = ttk.Label(self.root, text="CCTV AI - Temper.ai", font=("Segoe UI", 28, "bold"), foreground="#1e3a8a")
        self.canvas.create_window(450, 60, window=title)

        # Drop zone
        self.drop_frame = tk.Frame(self.root, bg="#e2e8f0", relief="solid", bd=3)
        self.drop_frame.configure(width=600, height=120)
        self.drop_label = tk.Label(self.drop_frame, text="Drop video files here\nor click to select",
                                  font=("Segoe UI", 14), bg="#e2e8f0", fg="#475569")
        self.drop_label.pack(expand=True)

        self.drop_frame.drop_target_register(DND_FILES)
        self.drop_frame.dnd_bind('<<Drop>>', self.on_drop)
        self.drop_frame.bind("<Button-1>", self.select_files)
        self.drop_label.bind("<Button-1>", self.select_files)

        self.canvas.create_window(450, 180, window=self.drop_frame)

        # Output path row
        self.output_path = tk.StringVar()
        ttk.Label(self.root, text="Output text file:", font=("Segoe UI", 11)).place(x=150, y=340)
        ttk.Entry(self.root, textvariable=self.output_path, width=60).place(x=280, y=340)
        ttk.Button(self.root, text="Browse...", command=self.browse_output).place(x=720, y=336)

        # Process button
        self.process_btn = ttk.Button(self.root, text="Start Processing", command=self.start_processing)
        self.canvas.create_window(450, 400, window=self.process_btn)

        # Circular progress
        self.progress_canvas = tk.Canvas(self.root, width=160, height=160, bg="#ffffff", highlightthickness=0)
        self.canvas.create_window(450, 510, window=self.progress_canvas)
        self.progress = 0
        self.draw_circle_progress()

        # Logs button
        ttk.Button(self.root, text="Show Logs", command=self.show_logs).place(x=400, y=600)

        # Close buttons
        ttk.Button(self.root, text="×", command=self.root.destroy, width=4, style="Accent.TButton").place(x=850, y=10)
        ttk.Button(self.root, text="Close", command=self.root.destroy).place(x=800, y=50)

        self.files = []
        self.logs = []

        self.root.mainloop()

    def draw_gradient(self):
        height = self.root.winfo_screenheight()
        limit = 650
        for i in range(limit):
            r = int(220 + (35 * i / limit))
            g = int(230 + (25 * i / limit))
            b = 255
            color = f"#{r:02x}{g:02x}{b:02x}"
            self.canvas.create_line(0, i, 900, i, fill=color)

    def draw_circle_progress(self):
        self.progress_canvas.delete("all")
        # Background circle
        self.progress_canvas.create_oval(15, 15, 145, 145, outline="#e2e8f0", width=12)
        # Progress arc (clockwise from top)
        angle = 3.6 * self.progress  # Fixed the typo here
        self.progress_canvas.create_arc(15, 15, 145, 145, start=90, extent=-angle,
                                        outline="#3b82f6", width=12, style="arc")
        # Text
        self.progress_canvas.create_text(80, 80, text=f"{self.progress}%",
                                        font=("Segoe UI", 24, "bold"), fill="#1e40af")

    def on_drop(self, event):
        files = self.root.tk.splitlist(event.data)
        cleaned = [f.strip("{}") for f in files]  # Windows adds {} around paths
        self.files.extend(cleaned)
        self.drop_label.config(text=f"{len(self.files)} file(s) selected")

    def select_files(self, event=None):
        files = filedialog.askopenfilenames(
            title="Select video files",
            filetypes=[("Video files", "*.mp4 *.avi *.mov *.mkv *.webm"), ("All files", "*.*")]
        )
        if files:
            self.files.extend(files)
            self.drop_label.config(text=f"{len(self.files)} file(s) selected")

    def browse_output(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text file", "*.txt"), ("All files", "*.*")]
        )
        if path:
            self.output_path.set(path)

    def start_processing(self):
        if not self.files:
            messagebox.showwarning("No files", "Please select at least one video file")
            return
        if not self.output_path.get():
            messagebox.showwarning("No output", "Please choose where to save the result")
            return

        # Disable button while processing
        self.process_btn.config(state="disabled")
        threading.Thread(target=self.process_files, daemon=True).start()

    def process_files(self):
        # ←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←
        # Here you will later put your real AI code (YOLO, OCR, etc.)
        # For now it just simulates work
        for i in range(1, 101):
            time.sleep(0.07)
            self.progress = i
            self.root.after(0, self.draw_circle_progress)
            self.logs.append(f"Processing... {i}% complete")
        # Finished
        self.root.after(0, lambda: messagebox.showinfo("Success", "All files processed successfully!"))
        self.root.after(0, lambda: self.process_btn.config(state="normal"))

        # Save simple log
        with open(self.output_path.get(), "w") as f:
            f.write("Processed files:\n" + "\n".join(self.files))

    def show_logs(self):
        log_win = tk.Toplevel(self.root)
        log_win.title("Processing Logs")
        log_win.geometry("700x500")
        text = tk.Text(log_win, font=("Consolas", 10))
        text.pack(fill="both", expand=True, padx=10, pady=10)
        text.insert("1.0", "\n".join(self.logs) if self.logs else "No logs yet.")

if __name__ == "__main__":
    TkinterDashboard()
