import os
import shutil
from pathlib import Path

# Folder to organize
SOURCE_FOLDER = Path("test_files")

# File extension categories
FILE_CATEGORIES = {
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".java", ".c", ".cpp", ".html", ".css", ".js"]
}

def get_category(file_name):
    extension = Path(file_name).suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


def get_unique_path(destination):
    if not destination.exists():
        return destination

    parent = destination.parent
    stem = destination.stem
    suffix = destination.suffix
    counter = 1

    while True:
        new_path = parent / f"{stem}_{counter}{suffix}"
        if not new_path.exists():
            return new_path
        counter += 1


def organize_files():
    moved = 0
    errors = 0

    if not SOURCE_FOLDER.exists():
        print("Source folder not found!")
        return

    print("\nStarting File Organizer...\n")

    with os.scandir(SOURCE_FOLDER) as entries:
        for entry in entries:
            if not entry.is_file():
                continue

            file_path = Path(entry.path)
            category = get_category(entry.name)

            try:
                category_folder = SOURCE_FOLDER / category
                category_folder.mkdir(exist_ok=True)

                destination = get_unique_path(
                    category_folder / file_path.name
                )

                shutil.move(str(file_path), str(destination))

                print(f"Moved: {file_path.name} -> {category}")
                moved += 1

            except (PermissionError, FileExistsError, OSError) as error:
                print(f"Error moving {entry.name}: {error}")
                errors += 1

    print("\n========== SUMMARY ==========")
    print(f"Total files moved: {moved}")
    print(f"Errors: {errors}")
    print("File organization completed!")


if __name__ == "__main__":
    organize_files()