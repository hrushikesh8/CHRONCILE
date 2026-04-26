```markdown
# 🎬 Chronicle: The BingePrep Engine (v2.0)

Chronicle is a lightweight, lightning-fast Python microservice designed to automate the ingestion and organization of local media libraries. It acts as the crucial "Data Prep" layer before files are sent to a media server (like Jellyfin or Plex) or a heavy-duty video processing pipeline.

## 🚀 Features

* **🌪️ The Omni-Dump Engine (v2.0):** Drop a massive folder of mixed TV shows into the app, and Chronicle will automatically heuristically identify, group, and process them without manual input.
* **Smart File Parsing:** Utilizes dynamic Regular Expressions (Regex) to extract Season and Episode numbers from chaotic file names, ignoring messy release-group formatting.
* **Metadata & Year Injection:** Automatically preserves video quality tags (1080p, 4K, 720p) and natively injects the "Series Premiere Year" directly from the API into the clean, standardized file name.
* **TVMaze API Integration:** Connects to the open TVMaze database to fetch official episode titles. Built to bypass ISP network blocks natively without requiring API keys or DNS changes.
* **Subtitle Synchronization:** Employs a Master/Servant architecture to actively seek out loose subtitle files (`.srt`, `.ass`) and strictly synchronize their names to perfectly match the newly organized video files.
* **Library Health Audit:** Features a deep folder-scanning radar that compares your local files against the official TVMaze database to generate a precise list of missing episodes.
* **Zero-Risk Simulation:** Includes a "Dry Run" execution mode to preview exact file system changes before any actual data is modified.
* **Background Observability:** Automatically generates a silent `history.csv` paper trail of all successful file operations for long-term system observability.
* **📦 Smart Utilities (v2.0):** Includes a "Volume Packer" to automatically chunk seasons into specific GB limits for FAT32 transfer, and a "Deep Scavenger" to cleanly extract files from nested scene-release folders.

## 🧠 System Architecture

Chronicle is built on a modular design pattern:
* **The Face (`main_gui.py`):** The multithreaded CustomTkinter GUI handling user input, drag-and-drop ingestion, and execution modes.
* **The Brain (`core/tmdb_api.py`):** The external networking module responsible for fetching accurate metadata.
* **The Hands (`core/file_manager.py`):** The local filesystem engine that handles the Regex parsing, directory creation, file moving, and auditing.
* **The Router (`core/omni_sorter.py`):** The heuristic batch processor that routes blind data dumps.
* **The Swiss Army Knife (`core/utilities.py`):** Dedicated physical file manipulation for packing and unpacking volumes.

## 🛠️ Installation & Setup

1. Clone the repository:
   ```bash
   git clone [https://github.com/hrushikesh8/chronicle.git](https://github.com/hrushikesh8/chronicle.git)
   ```
2. Navigate into the directory:
   ```bash
   cd chronicle
   ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 🎮 Usage

Run the engine natively via the GUI from your terminal:

```bash
python main_gui.py
```
*(Windows users can double-click `build_chronicle.bat` to compile a standalone `.exe`)*

**The interactive GUI will allow you to:**
1. Drag and drop the exact path to your messy folder.
2. Provide the official name of the TV show (or leave blank for Omni-Dump).
3. Select an execution mode (Simulation, Execution, Audit, or Utilities).

## 🗂️ Example Output

**Before Chronicle:**
```text
Messy_Downloads/
  ├── the.boys.S01 E01.1080p.webdl.x265.mkv
  ├── the.boys.S01 E01.srt
  └── the.boys.s01e02.720p.mkv
```

**After Chronicle (v2.0 Jellyfin-Ready):**
```text
The Boys (2019)/
  ├── Season 01/
  │   ├── The Boys (2019) S01E01 - The Name of the Game [1080p].mkv
  │   ├── The Boys (2019) S01E01 - The Name of the Game [1080p].srt
  │   └── The Boys (2019) S01E02 - Cherry [720p].mkv
```
```

---

### 🚀 How to Push to GitHub

Once those files are saved in your folder, open your terminal, make sure you are inside the `CHRONICLE` folder, and run these standard Git commands to push your **v2.0** masterpiece to the world:

```bash
git add .
git commit -m "🚀 v2.0 Release: Shipped Omni-Dump Engine, GUI interface, Smart Utilities, and Jellyfin Year-Injection"
git push -u origin main
```

Architected and developed by Hrushikesh Bunni.