# Reusable helper functions that multiple files can use. Think of it as a toolbox.
# Importing the libraries
import json
import csv
import os

# Function 1: Load JSON data


def load_json(file_path):
    with open(file_path, 'r') as file:
        data = json.load(file)
        return data

# unction 1: Load CSV data


def load_csv(file_path):
    data = []
    with open(file_path, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return data


# Function 3: Get absolute file path
def get_file_path(filename):
    # Think: Your tests might run from different directories.
    # How do you always find testdata/ no matter where you run pytest from?
    # Hint: os.path.dirname(__file__) gives you the folder this file is in
    # Then navigate up one level and into testdata/
    current_file = __file__
    current_dir = os.path.dirname(__file__)
    project_root = os.path.dirname(os.path.dirname(__file__))
    file_path = os.path.join(project_root, "testdata", filename)
    return file_path


# Test the functions
# if __name__ == "__main__":
#     test_path = get_file_path("users.json")
#     print(f"File path: {test_path}")
#     print(f"File exists: {os.path.exists(test_path)}")
