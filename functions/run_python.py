import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    working_abspath = os.path.abspath(working_directory)
    file_abspath = os.path.abspath(os.path.join(working_directory, file_path))
    
    if not file_abspath.startswith(working_abspath):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(file_abspath):
        return f'Error: File "{file_path}" not found.'
        
    if not file_abspath.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'
        
    result = ""
        
    try:
        result = subprocess.run(["python", file_abspath] + args, capture_output=True, text=True)
    except Exception as e:
        return f'Error: executing Python file: {e}'
    
    if (not result.stderr and not result.stdout):
        return "No output produced"
    
    re_string = f'STDOUT: {result.stdout} - STDERR: {result.stderr}'
    if result.returncode != 0:
        re_string += f' - Process exited with code {result.returncode}'
    
    return re_string
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run the python designated python file with any optional arguments, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the python file to be executed relative to the working directory"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Additional arguments to pass to the python script that is run - these are optional",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Argument to pass to the python script"
                )
            ),
        },
    ),
)