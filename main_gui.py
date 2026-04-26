import os
import sys
import threading
from datetime import datetime
import customtkinter as ctk
from tkinter import filedialog
from tkinterdnd2 import TkinterDnD, DND_FILES

# Import the new Time Machine logic
from core.tmdb_api import get_show_id
from core.file_manager import organize_and_rename, audit_missing_episodes, get_run_summaries, undo_target_run
from core.omni_sorter import process_omni_dump
from core.utilities import flatten_directory, pack_volumes

class TextRedirector(object):
    def __init__(self, widget):
        self.widget = widget
    def write(self, str):
        self.widget.insert("end", str)
        self.widget.see("end") 
    def flush(self):
        pass

class ChronicleGUI(ctk.CTk, TkinterDnD.DnDWrapper):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.TkdndVersion = TkinterDnD._require(self)

        self.title("Chronicle: The BingePrep Engine")
        self.geometry("700x750") 
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title_label = ctk.CTkLabel(self, text="🎬 CHRONICLE v2.0", font=("Arial", 28, "bold"))
        self.title_label.pack(pady=(20, 5))

        self.mode_var = ctk.StringVar(value="simulate")
        self.mode_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.mode_frame.pack(pady=10)

        ctk.CTkRadioButton(self.mode_frame, text="Simulation (Dry Run)", variable=self.mode_var, value="simulate").grid(row=0, column=0, padx=10, pady=5)
        ctk.CTkRadioButton(self.mode_frame, text="Execute (Top-Down)", variable=self.mode_var, value="execute").grid(row=0, column=1, padx=10, pady=5)
        ctk.CTkRadioButton(self.mode_frame, text="Audit Missing", variable=self.mode_var, value="audit").grid(row=1, column=0, padx=10, pady=5)
        ctk.CTkRadioButton(self.mode_frame, text="🌪️ Omni-Dump (Auto)", variable=self.mode_var, value="omni").grid(row=1, column=1, padx=10, pady=5)
        
        ctk.CTkRadioButton(self.mode_frame, text="🚜 Deep Scavenger", variable=self.mode_var, value="scavenge").grid(row=2, column=0, padx=10, pady=5)
        ctk.CTkRadioButton(self.mode_frame, text="📦 Volume Packer", variable=self.mode_var, value="pack").grid(row=2, column=1, padx=10, pady=5)

        self.show_entry = ctk.CTkEntry(self, width=300, placeholder_text="TV Show Name (For Execute/Simulate)")
        self.show_entry.pack(pady=10)

        self.drop_frame = ctk.CTkFrame(self, width=500, height=130, corner_radius=15, fg_color="#1E1E1E", border_width=2, border_color="#3A3A3A")
        self.drop_frame.pack(pady=10)
        self.drop_frame.pack_propagate(False)
        self.drop_label = ctk.CTkLabel(self.drop_frame, text="⏬ DRAG & DROP FOLDER HERE ⏬", font=("Arial", 16, "bold"), text_color="#555555")
        self.drop_label.place(relx=0.5, rely=0.5, anchor="center")
        
        self.drop_frame.drop_target_register(DND_FILES)
        self.drop_frame.dnd_bind('<<Drop>>', self.handle_drop)

        self.browse_btn = ctk.CTkButton(self, text="📁 Or Browse for Folder", fg_color="#444444", hover_color="#666666", command=self.browse_folder)
        self.browse_btn.pack(pady=(0, 10))

        # --- THE NEW TIME MACHINE BUTTON ---
        self.undo_btn = ctk.CTkButton(self, text="⏪ Open Time Machine (Undo)", fg_color="#8B0000", hover_color="#5C0000", command=self.open_time_machine)
        self.undo_btn.pack(pady=5)

        self.console_box = ctk.CTkTextbox(self, width=650, height=220, corner_radius=10, font=("Consolas", 12))
        self.console_box.pack(pady=15)
        
        sys.stdout = TextRedirector(self.console_box)

        print("✅ GUI Initialized. Time Machine Core online.")

    def handle_drop(self, event):
        folder_path = event.data.strip('{').strip('}')
        self.trigger_engine(folder_path)

    def browse_folder(self):
        folder_path = filedialog.askdirectory(title="Select Target Folder")
        if folder_path: 
            self.trigger_engine(folder_path)

    def trigger_engine(self, folder_path):
        mode = self.mode_var.get()
        show_name = self.show_entry.get().strip()
        gb_limit = None
        
        # --- GENERATE THE UNIQUE RUN ID ---
        run_id = f"RUN-{datetime.now().strftime('%Y%m%d-%H%M%S')}"

        if mode == "pack":
            dialog = ctk.CTkInputDialog(text="Enter precise GB limit per folder:", title="Volume Packer")
            gb_limit_str = dialog.get_input()
            if gb_limit_str is None: return
            try:
                gb_limit = float(gb_limit_str)
            except ValueError:
                print("❌ Error: Invalid input.")
                return

        threading.Thread(target=self.run_engine, args=(folder_path, mode, show_name, gb_limit, run_id), daemon=True).start()

    def run_engine(self, folder_path, mode, show_name, gb_limit, run_id):
        self.console_box.insert("end", "\n" + "="*50 + "\n")
        
        if mode == "scavenge":
            flatten_directory(folder_path, run_id=run_id)
            return
            
        if mode == "pack":
            pack_volumes(folder_path, max_size_gb=gb_limit, run_id=run_id)
            return

        if mode == "omni":
            process_omni_dump(folder_path, dry_run=False, run_id=run_id) 
            return

        if not show_name:
            print("❌ Error: You must enter a TV Show Name for Top-Down modes.")
            return

        print(f"📡 Querying TVMaze for '{show_name}'...")
        show_id, official_name = get_show_id(None, show_name)

        if not show_id:
            print(f"❌ Error: Could not find '{show_name}' in the database.")
            return

        if mode == "simulate":
            organize_and_rename(folder_path, official_name, None, show_id, dry_run=True)
        elif mode == "execute":
            organize_and_rename(folder_path, official_name, None, show_id, dry_run=False, run_id=run_id)
        elif mode == "audit":
            audit_missing_episodes(folder_path, official_name, None, show_id)

    # --- THE TIME MACHINE UI ---
    def open_time_machine(self):
        summaries = get_run_summaries()
        
        if not summaries:
            print("⚠️ Ledger is empty. No operations to undo.")
            return

        undo_win = ctk.CTkToplevel(self)
        undo_win.title("Time Machine Interface")
        undo_win.geometry("600x400")
        undo_win.transient(self) 

        ctk.CTkLabel(undo_win, text="⏪ Select a Batch to Revert", font=("Arial", 18, "bold")).pack(pady=10)

        self.selected_run = ctk.StringVar(value="")

        scroll = ctk.CTkScrollableFrame(undo_win, width=550, height=250)
        scroll.pack(pady=10)

        # Populate the scrollable list with the clean, recognizable summaries
        for run_id, desc in summaries:
            ctk.CTkRadioButton(scroll, text=desc, variable=self.selected_run, value=run_id).pack(anchor="w", pady=5, padx=10)

        def execute_undo():
            target_id = self.selected_run.get()
            if not target_id: return
            undo_win.destroy()
            # Send the selected target to the background thread
            threading.Thread(target=undo_target_run, args=(target_id,), daemon=True).start()

        ctk.CTkButton(undo_win, text="⚠️ REVERT SELECTED RUN", fg_color="#8B0000", hover_color="#5C0000", command=execute_undo).pack(pady=10)

if __name__ == "__main__":
    app = ChronicleGUI()
    app.mainloop()