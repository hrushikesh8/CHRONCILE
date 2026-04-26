import os
import re
import shutil
import requests
from core.file_manager import organize_and_rename

def guess_tv_show_info(filename):
    """
    Heuristic Regex: Looks for S01E01, 1x01, or Season 1.
    If it finds it, it cuts everything AFTER the tag, and returns the raw string before it.
    Example: 'the.boys.s01e01.1080p.mkv' -> 'the boys'
    """
    tv_pattern = re.compile(r'(?i)(.+?)[\.\s\-\_]*(?:s\d+e\d+|\d+x\d+|season\s*\d+)')
    match = tv_pattern.search(filename)
    if match:
        raw_name = match.group(1).replace('.', ' ').strip()
        return raw_name
    return None

def process_omni_dump(dump_folder, dry_run=True):
    print(f"\n🌪️ Igniting Omni-Sorter for: '{dump_folder}'")
    print("-" * 50)
    
    valid_exts = ('.mkv', '.mp4', '.avi', '.m4v', '.srt', '.ass')
    
    try:
        files = [f for f in os.listdir(dump_folder) if os.path.isfile(os.path.join(dump_folder, f)) and f.lower().endswith(valid_exts)]
    except FileNotFoundError:
        print("❌ Error: Dump folder path does not exist.")
        return

    # 1. Group files by their heuristic guess
    shows_found = {}
    movies_found = []

    for f in files:
        guessed_name = guess_tv_show_info(f)
        if guessed_name:
            if guessed_name not in shows_found:
                shows_found[guessed_name] = []
            shows_found[guessed_name].append(f)
        else:
            # If it lacks a TV tag, it's either a movie or junk
            movies_found.append(f)

    if not shows_found and not movies_found:
        print("⚠️ No valid media files found in the dump.")
        return

    # 2. Process the TV Shows (The Blind Faith Pipeline)
    for raw_name, show_files in shows_found.items():
        print(f"\n🔍 Analyzing heuristic guess: '{raw_name}'...")
        
        url = f"https://api.tvmaze.com/singlesearch/shows?q={raw_name}"
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                raw_title = data.get('name')
                premiered = data.get('premiered') # Gets format "2019-07-25"
                
                # Chop off the month and day, and format it as "Title (Year)"
                if premiered:
                    year = premiered.split('-')[0]
                    official_name = f"{raw_title} ({year})"
                else:
                    official_name = raw_title
                    
                show_id = data.get('id')
                
                print(f"   ✅ API Match: '{official_name}' (ID: {show_id})")
                
                # Create a staging directory for this specific show
                staging_folder = os.path.join(dump_folder, official_name)
                
                if not dry_run:
                    os.makedirs(staging_folder, exist_ok=True)
                    for file in show_files:
                        old_path = os.path.join(dump_folder, file)
                        new_path = os.path.join(staging_folder, file)
                        shutil.move(old_path, new_path)
                    
                    # 🚀 The Handoff: Trigger the bulletproof v1.3 engine on the new folder
                    print(f"   🔄 Handing off to BingePrep Engine...")
                    organize_and_rename(staging_folder, official_name, None, show_id, dry_run=False)
                else:
                    print(f"   [DRY RUN] Would group {len(show_files)} files and process as '{official_name}'.")

        except Exception as e:
            print(f"   ❌ API Error or Show not found for '{raw_name}': {e}")

    # 3. Warn the user about Movies
    if movies_found:
        print("\n🍿 Movie / Unidentified Pipeline:")
        for m in movies_found:
            print(f"   🎞️ {m}")
        print("   (Chronicle currently only processes TV Shows. These files were left untouched.)")
        
    print("\n" + "-" * 50)
    print("✅ Omni-Dump Processing Complete.")