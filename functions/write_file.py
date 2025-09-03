import os
from google.genai import types

def write_file(working_directory, file_path, content):
    working_abspath = os.path.abspath(working_directory)
    file_abspath = os.path.abspath(os.path.join(working_directory, file_path))
    
    if not file_abspath.startswith(working_abspath):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    try:
        if not os.path.exists(file_abspath):
            os.makedirs(os.path.dirname(file_abspath), exist_ok=True)
    except Exception as e:
        print('Error:' + str(e))
    
    try:
        with open(file_abspath, "w") as f:
            f.write(content)
    except Exception as e:
        print('Error:' + str(e))
    
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
   
   
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrite the contents of the designated file with the contents passed to the function, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to be written to relative to the working directory"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Text content to be written to the file",
            ),
        },
    ),
)     
        
