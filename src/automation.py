"""automation.py coordinates the primary systems automation workflow executed by setup.sh."""
"""
This program will search a given directory for duplicate files and list their locations in filenames.txt

"""
import os 
import re 
from pathlib import Path
import shutil
import hashlib

filenames_list = {}
duplicates_list = {}
current_dir = os.getcwd()

def hash_file(path, blocksize=65536):
    hash = hashlib.sha256()
    try:
        with open(path, 'rb') as afile:
                buf = afile.read(blocksize)
                while len(buf) > 0:
                    hash.update(buf)
                    buf = afile.read(blocksize)
        return hash.hexdigest()
    except OSError as e:
        print(f"Could not process file {path}. Skipping file. Error: {3}")
        return None

def search_dir(current_dir):
    exclude = set([".git", "ignore"])
    hashed_list = {}
    duped_hash = {}

    for root, dirs, files in os.walk(current_dir):
        [dirs.remove(d) for d in list(dirs) if d in exclude]
        for filename in files:
            full_path = os.path.join(root, filename)
            
            file_hash = hash_file(full_path)

            if file_hash is None:
                continue
            if file_hash in hashed_list:
                if file_hash not in duped_hash:
                    duped_hash[file_hash] = [hashed_list[file_hash]]
                duped_hash[file_hash].append(full_path)
            else:
                hashed_list[file_hash] = full_path
    return duped_hash
                

def calculate_wasted_space(duplicates_list):
    total_size = 0
    checked_paths = set()

    for filename, paths in duplicates_list.items():
        for path in paths:
            if path not in checked_paths:
                total_size += os.path.getsize(path)
                checked_paths.add(path)
    return total_size

def format_size(size):
    if size == 0:
        return "0 Bytes"
    i = 0
    units = ['Bytes', 'KB', 'MB', 'GB', 'TB', 'PB', 'EB', 'ZB', 'YB']

    while size >= 1024 and i < len(units) -1:
        size /= 1024.0
        i +=1
    return f"{size:.2f} {units[i]}"

def quarantine_dupes(duplicates_list, quarantine_path):
    os.makedirs(quarantine_path, exist_ok=True)
    moved_files = 0

    for filename, paths in duplicates_list.items():
        keeper_path = paths[0]

        for duplicate_path in paths[1:]:
            destination_path = os.path.join(quarantine_path, os.path.basename(duplicate_path))
            counter = 1
            while os.path.exists(destination_path):
                name, ext = os.path.splitext(os.path.basename(duplicate_path))
                destination_path = os.path.join(quarantine_path, f"{name}_{counter}{ext}")
                counter +=1
            try:
                shutil.move(duplicate_path, destination_path)
                moved_files +=1
            except Exception as e:
                print(f"Error moving file {duplicate_path}: {e}")
    return moved_files





# Placeholder function showcasing where the automation task will live.
def main():
    duplicates = search_dir(current_dir)
    dupeCount = 0
    wasted_space = "0 Bytes"

    if duplicates:

        total_size_wasted = calculate_wasted_space(duplicates)
        wasted_space = format_size(total_size_wasted)

        for file_hash, paths in duplicates.items():       
            example_filename = os.path.basename(paths[0])    
            print(f"File: '{example_filename}' ")
            print("    Locations:")
            for path in paths:
                print(f"     - {path}")
        
        quarantine_folder_name = "output/duplicate_files"
        quarantine_path = os.path.join(current_dir, quarantine_folder_name)
        dupeCount = quarantine_dupes(duplicates, quarantine_path)
                
    else:
        print("No duplicate files found.")
    
    print("Data Summaries")
    print(f"There are a total of {sum(len(paths) for paths in duplicates.values())} duplicates")
    print(f"The total wasted space is: {wasted_space}")
    print(f"The total amount of files moved into the quarantine folder were: {dupeCount}")

if __name__ == "__main__":
    main()
