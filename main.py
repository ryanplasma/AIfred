import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys

from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python import schema_run_python_file
from functions.call_function import call_function

if (len(sys.argv) > 1):
    prompt=sys.argv[1]
    flags=sys.argv[2:]
    verbose = "--verbose" in flags
else:
    print("No prompt provided")
    sys.exit(1)

load_dotenv(override=True)
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

messages = [
    types.Content(role="user", parts=[types.Part(text=prompt)])
]

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_run_python_file, 
        schema_write_file,
        schema_get_file_content
    ]
)

iterations = 0
while (iterations < 20):
    response = client.models.generate_content(
        model="gemini-2.0-flash", 
        contents=messages, 
        config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                tools=[available_functions]
            )
    )

    if response.function_calls:
        for function_call in response.function_calls:
            result = call_function(function_call)
            if result.parts[0].function_response.response:
                payload = result.parts[0].function_response.response.get("result", "")
                msg_text = f"function results:\n{payload}"
                if verbose:
                    print(f"-> {result.parts[0].function_response.response}")
                response_content = types.Content(
                    role="user",  # or "tool" if you prefer
                    parts=[types.Part(text=str(msg_text))]
                )
                messages.append(response_content)
                iterations = iterations + 1
            else:
                raise Exception("Bad")
    else:
        print(response.text)
        iterations = 20

if verbose:
    print("User prompt: " + prompt)
    print("Prompt tokens: " + str(response.usage_metadata.prompt_token_count))
    print("Response tokens: " + str(response.usage_metadata.candidates_token_count))


