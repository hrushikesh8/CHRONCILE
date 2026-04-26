# 🏛️ Architecture & System Design
**Chronicle: The BingePrep Engine**

This document outlines the underlying engineering principles, data pipelines, and fault-tolerance mechanisms that power the Chronicle engine. It is intended for developers and system architects reviewing the codebase.

---

## 1. The Microservice Architecture
Chronicle is built on a "Master/Servant" microservice design pattern, cleanly separating the user interface from the filesystem execution. 

* **The Face (`main.py`):** The CLI interface handles all human interaction. It gathers execution parameters and blindly passes them to the backend. This strict separation of concerns means the CLI can be entirely replaced with a native GUI (like CustomTkinter) without rewriting a single line of the sorting logic.
* **The Brain (`core/tmdb_api.py`):** The external networking module responsible for fetching accurate, real-time metadata.
* **The Hands (`core/file_manager.py`):** The backend engine that executes regex parsing, directory creation, file moving, and auditing.

## 2. The Data Pipeline (Bypassing Limits)
Instead of relying on legacy APIs that require authentication and are frequently blocked by local ISPs, Chronicle leverages the open **TVMaze REST API**. 

Because TVMaze's endpoint architecture delivers an entire show's metadata (every episode across all seasons) in a single, lightweight JSON payload, it eliminates the need for sequential season-by-season querying. This effectively bypasses the need for complex asynchronous multi-threading, achieving near-instant network responses and drastically reducing API overhead.

## 3. The Sorting Logic (Regex & Synchronization)
The core engine operates purely on string manipulation via dynamic Regular Expressions (Regex). 

* **Smart Extraction:** It scans chaotic file names and isolates the Season and Episode numbers regardless of the release group's formatting (e.g., `S01E05`, `s1 e5`, `S01-E05`). 
* **Metadata Injection:** It extracts crucial video data (like `[1080p]` and `- Part 1`) from the messy file and injects it into the clean, standardized output string.
* **Master/Servant Subtitle Sync:** Once the primary video file is renamed, the engine loops back through the directory to find the corresponding subtitle file (`.srt`, `.ass`). It forces the subtitle to perfectly clone the video's new name, ensuring seamless playback compatibility with enterprise media servers like Plex or Jellyfin.

## 4. Fault Tolerance & Safety Nets
Chronicle operates under the assumption that user data is sacred. The engine features several layers of defense to prevent data loss:

* **The Dry Run (Simulation):** Allows the user to simulate the entire batch process in RAM, outputting a detailed preview of filesystem changes without touching the hard drive.
* **The Collision Handler:** Prevents accidental overwrites. If a duplicate file is detected in the target directory (e.g., downloading both a 720p and 1080p version), the engine safely appends a `_v2` tag.
* **The Time Heist (Rollback):** Every successful file movement is recorded as an absolute path in an invisible `history.csv` ledger. If a mistake is made, the engine can read this log in reverse, physically returning every file to its exact starting position and sweeping up the empty directories it left behind.
* **The Junk Sweeper:** After successful extraction, a background sanitization loop deletes leftover release-group artifacts (`.txt`, `.nfo`, `.url`) and removes empty source folders.