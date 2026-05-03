import os
import shutil

# Folder to organize (Desktop)
folder_path = os.path.expanduser("~/Desktop")

# File type folders
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Music": [".mp3", ".wav"],
    "Programs": [".exe", ".msi"],
}

# Create folders if not exist
for folder in file_types:
    os.makedirs(os.path.join(folder_path, folder), exist_ok=True)

# Move files
for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)

    if os.path.isfile(file_path):
        for folder, extensions in file_types.items():
            if any(file.lower().endswith(ext) for ext in extensions):
                shutil.move(file_path, os.path.join(folder_path, folder, file))
                break

print("Desktop organized successfully ✅")