import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    working_abspath=os.path.abspath(working_directory)
    full_abspath=os.path.abspath(os.path.join(working_directory, directory))
    
    if (not full_abspath.startswith(working_abspath)):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if (not os.path.isdir(full_abspath)):
        return f'Error: "{directory}" is not a directory'
    
    contents=os.listdir(full_abspath)
    details = []
    for item in contents:
        name = item
        file_size = os.path.getsize(full_abspath + '/' + item)
        is_dir = os.path.isdir(full_abspath + '/' + item)
        details.append(f'- {item}: file_size={file_size} bytes, is_dir={is_dir}')
    
    return "\n".join(details)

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
    