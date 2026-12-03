import os
import shutil
from pathlib import Path

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Music": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z"],
    "Programs": [".py", ".java", ".cpp", ".exe"]
}

def organize_files(folder):
    folder = Path(folder)

    if not folder.is_dir():
        print("Invalid folder!")
        return

    moved = 0

    for file in list(folder.iterdir()):
        if not file.is_file():
            continue

        extension = file.suffix.lower()
        category = "Others"

        for name, extensions in FILE_TYPES.items():
            if extension in extensions:
                category = name
                break

        destination = folder / category
        destination.mkdir(exist_ok=True)

        target = destination / file.name

        # Avoid overwriting existing files
        if target.exists():
            print(f"Skipped duplicate: {file.name}")
            continue

        shutil.move(str(file), str(target))
        print(f"Organized: {file.name} -> {category}")
        moved += 1

    print("\n--------------------------")
    print("FILE ORGANIZATION COMPLETE")
    print(f"Files organized: {moved}")
    print("--------------------------")


if __name__ == "__main__":
    print("SMART FILE ORGANIZER")
    path = input("Enter folder path: ").strip().strip('"')
    organize_files(path)
