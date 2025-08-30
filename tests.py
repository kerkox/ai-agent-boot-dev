from pdb import run
from functions.run_python import run_python_files

test_inputs = [
    {"working_directory": "calculator", "file": "main.py"},
    {"working_directory": "calculator", "file": "main.py", "args": ["3 + 5"]},
    {"working_directory": "calculator", "file": "tests.py"},
    {"working_directory": "calculator", "file": "../main.py"},
    {"working_directory": "calculator", "file": "nonexistent.py"},
]

for test_input in test_inputs:
    working_directory = test_input["working_directory"]
    file = test_input["file"]
    args = test_input.get("args", [])
    print(f"\nResult for '{file}', file:")
    print(run_python_files(working_directory, file, args)+"\n\n")