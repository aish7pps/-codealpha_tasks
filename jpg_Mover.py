import os
import shutil

# Source and destination folders
source_folder = input("Enter the source folder path: ")
destination_folder = input("Enter the destination folder path: ")

# Create destination folder if it doesn't exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)
    print(f"Created destination folder: {destination_folder}")

# Move all .jpg files
files_moved = 0
for file_name in os.listdir(source_folder):
    if file_name.lower().endswith(".jpg"):
        source_path = os.path.join(source_folder, file_name)
        dest_path = os.path.join(destination_folder, file_name)
        shutil.move(source_path, dest_path)
        files_moved += 1
        print(f"Moved: {file_name}")

print(f"\nTotal .jpg files moved: {files_moved}")
