import os
import re

def clean_name(name):
    """Apply renaming rules:
       - Replace spaces with dots
       - Replace apostrophes with underscores
       - Remove all brackets: (), [], {}
    """
    name = name.replace(' ', '.')
    name = name.replace("'", '_')
    name = name.replace("\"", '_')
    name = name.replace(",", '_')
    name = name.replace("-NA-", '-')
    name = name.replace("&", 'n')
    # Remove all types of brackets
    name = re.sub(r'[\(\)\[\]\{\}]', '', name)
    return name

def rename_all(root_path):
    """Recursively renames files and directories from bottom up."""
    for dirpath, dirnames, filenames in os.walk(root_path, topdown=False):
        # Rename files
        for filename in filenames:
            old_path = os.path.join(dirpath, filename)
            new_filename = clean_name(filename)
            new_path = os.path.join(dirpath, new_filename)
            if old_path != new_path:
                os.rename(old_path, new_path)

        # Rename directories
        for dirname in dirnames:
            old_dir_path = os.path.join(dirpath, dirname)
            new_dirname = clean_name(dirname)
            new_dir_path = os.path.join(dirpath, new_dirname)
            if old_dir_path != new_dir_path:
                os.rename(old_dir_path, new_dir_path)

if __name__ == '__main__':
    root_directory = input("Enter the path to the root directory: ").strip()
    if os.path.isdir(root_directory):
        rename_all(root_directory)
        print("Renaming completed.")
    else:
        print("Invalid directory path.")
