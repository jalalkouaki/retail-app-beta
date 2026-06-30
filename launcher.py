import tkinter as tk
from tkinter import ttk, messagebox
import subprocess
import threading
import webbrowser
import sys
import os

class DashboardLauncher(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Retail Dashboard Launcher")
        self.geometry("450x300")
        self.configure(padx=20, pady=20)
        
        self.server_process = None
        
        # Header
        ttk.Label(self, text="Dashboard Configuration", font=("Helvetica", 14, "bold")).pack(pady=(0, 20))
        
        # Host Input
        host_frame = ttk.Frame(self)
        host_frame.pack(fill="x", pady=5)
        ttk.Label(host_frame, text="Server Address:", width=15).pack(side="left")
        self.host_entry = ttk.Entry(host_frame)
        self.host_entry.insert(0, "localhost")
        self.host_entry.pack(side="left", fill="x", expand=True)
        
        # Port Input
        port_frame = ttk.Frame(self)
        port_frame.pack(fill="x", pady=5)
        ttk.Label(port_frame, text="Port Number:", width=15).pack(side="left")
        self.port_entry = ttk.Entry(port_frame)
        self.port_entry.insert(0, "8501")
        self.port_entry.pack(side="left", fill="x", expand=True)
        
        # Status Label
        self.status_label = ttk.Label(self, text="Server is stopped.", foreground="red")
        self.status_label.pack(pady=15)
        
        # Button Frame
        btn_frame = ttk.Frame(self)
        btn_frame.pack(fill="x", pady=5)
        
        # Run Button
        self.run_button = ttk.Button(btn_frame, text="▶ Run Dashboard", command=self.run_server)
        self.run_button.pack(side="left", expand=True, fill="x", padx=5)
        
        # Stop Button
        self.stop_button = ttk.Button(btn_frame, text="⏹ Stop Server", command=self.stop_server, state="disabled")
        self.stop_button.pack(side="right", expand=True, fill="x", padx=5)

    def run_server(self):
        host = self.host_entry.get().strip()
        port = self.port_entry.get().strip()
        
        if not port.isdigit():
            messagebox.showerror("Error", "Port must be a number.")
            return
            
        script_dir = os.path.dirname(os.path.abspath(__file__))
        dashboard_path = os.path.join(script_dir, "retail_dashboard.py")
            
        command = [
            sys.executable, "-m", "streamlit", "run", dashboard_path,
            "--server.address", host,
            "--server.port", port
        ]
        
        try:
            # We use CREATE_NO_WINDOW on Windows to prevent a new command prompt from popping up
            flags = 0
            if sys.platform == "win32":
                flags = subprocess.CREATE_NO_WINDOW
                
            self.server_process = subprocess.Popen(
                command, 
                stdout=subprocess.PIPE, 
                stderr=subprocess.PIPE,
                creationflags=flags
            )
            
            self.status_label.config(text=f"Server running on http://{host}:{port}", foreground="green")
            self.run_button.config(state="disabled")
            self.stop_button.config(state="normal")
            
            # Open browser automatically after a short delay
            url = f"http://{host}:{port}"
            threading.Timer(2.0, lambda: webbrowser.open(url)).start()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to start server:\n{e}")

    def stop_server(self):
        if self.server_process:
            self.server_process.terminate()
            self.server_process = None
            
        self.status_label.config(text="Server is stopped.", foreground="red")
        self.run_button.config(state="normal")
        self.stop_button.config(state="disabled")
        
    def destroy(self):
        self.stop_server()
        super().destroy()

if __name__ == "__main__":
    app = DashboardLauncher()
    app.mainloop()
