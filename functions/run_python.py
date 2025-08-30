import os
import subprocess
from google.genai import types
from functions.is_outside_path_os import is_outside_path_os

def run_python_file(working_directory, file_path, args=[]):
    try:
        absolute_path = os.path.join(working_directory, file_path)
        if is_outside_path_os(absolute_path, working_directory):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.exists(absolute_path):
            return f'Error: File "{file_path}" not found.'        
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file.'
        
        completed_process = subprocess.run(['python3', absolute_path] + args, check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30)
        
        if completed_process.returncode != 0:
            return f'Process exited with code {completed_process.returncode}'
        if len(completed_process.stdout) == 0 and len(completed_process.stderr) == 0:
            return 'No output produced.'
        return f'STDOUT:\n{completed_process.stdout} STDERR:\n{completed_process.stderr}'
    except Exception as e:
        return f'Error: executing Python file: {e}'
    

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Arguments to pass to the Python script.",
                ),
            ),
        },
    ),
)