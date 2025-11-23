"""automation.py coordinates the primary systems automation workflow executed by setup.sh."""
"""
This program will search a given directory for duplicate file names and list their locations in filenames.txt

"""
import os 
import re 
from pathlib import Path

filenames_list = {}
duplicates_list = {}
current_dir = os.getcwd()

def search_dir(current_dir):
    exclude = set([".git"])
    for root, dirs, files in os.walk(current_dir):
        [dirs.remove(d) for d in list(dirs) if d in exclude]
        for filename in files:
            full_path = os.path.join(root, filename)

            if filename in filenames_list:
                if filename not in duplicates_list:
                    duplicates_list[filename] = [filenames_list[filename]]
                duplicates_list[filename].append(full_path)
            else:
                filenames_list[filename] = full_path
    return duplicates_list


# Placeholder function showcasing where the automation task will live.
def main():
    duplicates = search_dir(current_dir)

    if duplicates:
        for filename, paths in duplicates.items():
            print(f" '{filename}:'")
            for path in paths:
                print(f"    - {path}")
    else:
        print("No duplicates found.")


if __name__ == "__main__":
    main()
