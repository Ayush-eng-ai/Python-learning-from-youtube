import os

# Specify the directory path; use '.' for the current directory
directory_path = '.'

try:
    # List all entries in the directory
    entries = os.listdir(directory_path)
    print(f"Contents of '{directory_path}'/:")
    for entry in entries:
        print(entry)
except FileNotFoundError:
    print(f"The directory '{directory_path}' does not exist.")
except PermissionError:
    print(f"Permission denied for accessing '{directory_path}'.")
