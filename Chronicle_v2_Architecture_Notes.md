# 🏗️ Chronicle v2.0: Architecture & Optimization Logs

This document tracks the major architectural shifts, optimizations, and feature deprecations made during the upgrade to v2.0. It serves as a historical record of system design choices.

## 🚀 Architectural Optimizations

* **Automated API Year Injection:** * *The Problem:* Relying on the user to manually input the correct release year for media server compatibility introduced human error and UI clutter. 
  * *The Solution:* The engine now automatically extracts the `premiered` year directly from the TVMaze JSON response, formats it, and permanently attaches it to the `official_name` variable. This guarantees 100% database match accuracy for Jellyfin/Plex behind the scenes.

* **Dynamic GUI Popups:** * *The Problem:* The main dashboard was becoming cluttered with single-use input fields (like the GB limit text box for the Volume Packer).
  * *The Solution:* Removed static text boxes for utility tools. The application now utilizes dynamic OS-level popup dialogs that only appear when a specific utility is triggered, preserving the sleek, dark-mode aesthetic of the main dashboard.

* **Microservice Separation (Zip Functionality):** * *The Decision:* A proposed feature to automatically `.zip` packed volumes was intentionally omitted from Chronicle. 
  * *The Rationale:* To maintain strict microservice principles, Chronicle acts strictly as the **Ingestion/Librarian Engine**. Archival, compression, and heavy processing functionalities have been properly delegated to the **VidFlow** microservice pipeline.

## 🗑️ Deprecations & Removals

* **The "Year Window" Text Input:** Deprecated. Replaced entirely by the Automated API Year Injection logic mentioned above.
* **Hardcoded Size Caps:** Deprecated the hardcoded 2.0GB limit in the volume packer. Replaced with a flexible float-input system allowing for precise variable limits (e.g., 1.9GB, 4.5GB).
* **TMDb Integration for TV:** Deprecated. Replaced entirely with TVMaze for faster, unblocked regional access and lighter JSON payloads. (TMDb logic remains securely paused for a future standalone Movie pipeline).