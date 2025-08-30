from google.genai import types
from functions.is_outside_path_os import is_outside_path_os
import os 

def get_files_info(working_directory, directory="."):
    absolute_path = os.path.join(working_directory, directory)
    if is_outside_path_os(absolute_path, working_directory):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(absolute_path):
        return f'Error: "{directory}" is not a directory'
    return get_directory_contents(absolute_path)

def get_directory_contents(path):
    try:
        items = os.listdir(path)
        files_info = []
        for item in items:
            try:
                item_path = os.path.join(path, item)
                size = os.path.getsize(item_path)
                if os.path.isfile(item_path):
                    files_info.append(f'- {item}: file_size:{size} bytes, is_dir=False')
                elif os.path.isdir(item_path):
                    files_info.append(f'- {item}: file_size:{size} bytes, is_dir=True')
            except Exception as e:
                files_info.append(f'Error: {e}')
        return "\n".join(files_info) if files_info else "No files or directories found."
    except Exception as e:
        return f"Error accessing directory: {e}"
    
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)