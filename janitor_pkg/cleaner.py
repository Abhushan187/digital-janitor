import os
import shutil
import argparse
from pathlib import Path

# 1. Define the categories and their extensions
DIRECTORIES = {
    "IMAGES": [".jpeg", ".jpg", ".tiff", ".gif", ".bmp", ".png", ".bpg", ".svg"],
    "VIDEOS": [".avi", ".flv", ".wmv", ".mov", ".mp4", ".webm", ".vob", ".mng"],
    "DOCUMENTS": [".oxps", ".epub", ".pages", ".docx", ".doc", ".fdf", ".ods",
                  ".odt", ".pwi", ".xsn", ".xps", ".dotx", ".docm", ".dox",
                  ".rvg", ".rtf", ".rtfd", ".wpd", ".xls", ".xlsx", ".ppt",
                  ".pptx", ".pdf", ".txt", ".md"],
    "ARCHIVES": [".a", ".ar", ".cpio", ".iso", ".tar", ".gz", ".rz", ".7z",
                 ".dmg", ".rar", ".xar", ".zip"],
    "AUDIO": [".aac", ".aa", ".aac", ".dvf", ".m4a", ".m4b", ".m4p", ".mp3",
              ".msv", "ogg", "oga", ".raw", ".vox", ".wav", ".wma"],
}

def organize_files(directory_path):
    path = Path(directory_path)
    
    # Check if path exists
    if not path.exists():
        print(f"❌ Error: The directory '{path}' does not exist.")
        return

    print(f"🧹 Scanning: {path} ...")
    
    # 2. Iterate over every file in the directory
    for file_path in path.iterdir():
        if file_path.is_dir():
            continue # Skip folders, we only move files

        file_extension = file_path.suffix.lower()
        
        # 3. Match extension to category
        moved = False
        for category, extensions in DIRECTORIES.items():
            if file_extension in extensions:
                # Create category folder (e.g., Downloads/IMAGES)
                target_dir = path / category
                target_dir.mkdir(exist_ok=True)
                
                # Move the file
                shutil.move(str(file_path), str(target_dir / file_path.name))
                print(f"✨ Moved: {file_path.name} -> {category}/")
                moved = True
                break
        
        # Optional: Move unknown files to a "MISC" folder
        if not moved:
            misc_dir = path / "MISC"
            misc_dir.mkdir(exist_ok=True)
            shutil.move(str(file_path), str(misc_dir / file_path.name))
            print(f"📦 Moved: {file_path.name} -> MISC/")

def main():
    # 4. Set up the CLI command argument
    parser = argparse.ArgumentParser(description="Clean up your messy folders instantly.")
    parser.add_argument("path", help="The absolute path to the directory you want to clean.")
    
    args = parser.parse_args()
    organize_files(args.path)

if __name__ == "__main__":
    main()