import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import time
import os

class CustomTitleBar(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#333333", relief="raised", bd=0)
        self.parent = parent

        # Title
        self.title_label = tk.Label(self, text="CCTV Tamper Analysis", fg="white", bg="#333333", font=("Arial", 12, "bold"))
        self.title_label.pack(side="left", padx=10)
        self.title_label.bind("<Button-1>", self.start_move)
        self.title_label.bind("<B1-Motion>", self.do_move)

        # Buttons
        self.min_button = tk.Button(self, text="_", command=parent.iconify, bg="#333333", fg="white", relief="flat")
        self.min_button.pack(side="right", padx=5)
        self.close_button = tk.Button(self, text="X", command=parent.quit, bg="#333333", fg="white", relief="flat")
        self.close_button.pack(side="right", padx=5)

        self.pack(fill="x")

    def start_move(self, event):
        self.x = event.x
        self.y = event.y

    def do_move(self, event):
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.parent.winfo_x() + deltax
        y = self.parent.winfo_y() + deltay
        self.parent.geometry(f"+{x}+{y}")

class MainApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("CCTV Tamper Analysis")
        self.geometry("600x400")
        self.overrideredirect(True)  # Frameless
        self.configure(bg="#333333")

        self.title_bar = CustomTitleBar(self)

        self.main_frame = tk.Frame(self, bg="#333333", padx=20, pady=20)
        self.main_frame.pack(fill="both", expand=True)

        # Style
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TButton", background="#333333", foreground="white", borderwidth=0, padding=10, font=("Arial", 10))
        style.map("TButton", background=[("active", "#008FAA")])
        style.configure("TProgressbar", thickness=20, troughcolor="#333333", background="#008FAA")
        style.configure("TLabel", background="#333333", foreground="white", font=("Arial", 10))

        # Upload button
        self.upload_btn = ttk.Button(self.main_frame, text="Upload Video(s)", command=self.upload_videos)
        self.upload_btn.pack(pady=10)

        # Selected files label
        self.files_label = ttk.Label(self.main_frame, text="No videos selected", wraplength=500)
        self.files_label.pack(pady=10)

        # Start button
        self.start_btn = ttk.Button(self.main_frame, text="Start Analysis", command=self.start_analysis)
        self.start_btn.pack(pady=10)

        # Progress bar
        self.progress = ttk.Progressbar(self.main_frame, mode="determinate", length=500)
        self.progress.pack(pady=10)

        # Logs
        self.logs = tk.Text(self.main_frame, height=5, bg="#333333", fg="white", bd=0, highlightthickness=0)
        self.logs.pack(pady=10, fill="x")

        # Output label
        self.output_label = ttk.Label(self.main_frame, text="")
        self.output_label.pack(pady=10)

        self.selected_files = []

    def upload_videos(self):
        files = filedialog.askopenfilenames(title="Select Videos", filetypes=[("Video Files", "*.mp4 *.avi *.mov")])
        if files:
            self.selected_files = list(files)[:2]  # Limit to 2
            self.files_label.config(text="Selected videos:\n" + "\n".join(self.selected_files))
            self.logs.insert(tk.END, "Videos uploaded successfully.\n")

    def start_analysis(self):
        if not self.selected_files:
            self.logs.insert(tk.END, "Error: No videos selected.\n")
            return
        self.progress["value"] = 0
        self.logs.insert(tk.END, "Starting analysis...\n")
        self.start_btn.config(state="disabled")
        threading.Thread(target=self.simulate_analysis).start()

    def simulate_analysis(self):
        for i in range(0, 101, 10):
            time.sleep(0.5)
            self.progress["value"] = i
            self.logs.insert(tk.END, f"Processing at {i}%...\n")
            self.logs.see(tk.END)
        with open("output.txt", "w") as f:
            f.write("Dummy analysis output: No tampering detected.")
        self.output_label.config(text=f"Output saved to: {os.path.abspath('output.txt')}")
        self.logs.insert(tk.END, "Analysis complete.\n")
        self.start_btn.config(state="normal")

if __name__ == "__main__":
    app = MainApp()
    app.mainloop()