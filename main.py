import sys
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions import (
    schema_get_file_content,
    schema_get_files_info,
    schema_run_python_file,
    schema_write_file,
    call_function
)

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)
input = sys.argv
verbose = False

if len(input) < 2:
    print("Error prompt not provided")
    sys.exit(1)

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""
user_prompt = input[1]
if "--verbose" in input[2:]:
    verbose = True

messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)])
]

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)

result = client.models.generate_content(
    model="gemini-2.0-flash-001",
    contents=messages,
    config=types.GenerateContentConfig(
        tools=[available_functions],
        system_instruction=system_prompt
    )
)


if result.function_calls:
    for function_call in result.function_calls:
        function_result = call_function(function_call, verbose=verbose)
        parts = function_result.parts if function_result.parts else []
        if (len(parts) == 0 or parts[0].function_response is None or
            parts[0].function_response.response is None):
            raise Exception("Fatal Exception")
        elif verbose:
            print(f"-> {parts[0].function_response.response['result']}")
else:
    print(result.text)
metadata = result.usage_metadata

if verbose:
    print(f"User prompt: {user_prompt}")
    prompt_token_count = 0
    candidates_token_count = 0
    if metadata:
        prompt_token_count = metadata.prompt_token_count
        candidates_token_count = metadata.candidates_token_count
    print(
        f"Prompt tokens: {prompt_token_count}",
    )
    print(f"Response tokens: {candidates_token_count}")
