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


def talk_to_model():
    try:
        result = client.models.generate_content(
            model="gemini-2.0-flash-001",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt
            )
        )

        metadata = result.usage_metadata

        # Log de uso si se solicita verbosidad
        if verbose:
            print(f"User prompt: {user_prompt}")
            prompt_token_count = 0
            candidates_token_count = 0
            if metadata:
                prompt_token_count = metadata.prompt_token_count
                candidates_token_count = metadata.candidates_token_count
            print(f"Prompt tokens: {prompt_token_count}")
            print(f"Response tokens: {candidates_token_count}")

        # 1) Si hay llamadas a funciones, procésalas primero y continúa el loop
        if result.function_calls:
            # Añadimos el contenido del modelo que contiene la llamada a función para mantener el contexto
            if result.candidates:
                for candidate in result.candidates:
                    if candidate.content is not None:
                        messages.append(candidate.content)
                        break
            for function_call in result.function_calls:
                function_result = call_function(function_call, verbose=verbose)
                # Añadimos la respuesta de la herramienta tal cual (role="tool")
                messages.append(function_result)
            return True

        # 2) Si no hay llamadas a funciones, imprimimos el texto final y terminamos
        if result.text:
            print("Final response:")
            print(result.text)
            return False

        # 3) Fallback: sin texto ni llamadas a funciones
        print("No text or function call returned.")
        return False
    except Exception as e:
        print(f"Error occurred: {e}")
        return False

LIMIT_ITERATIONS = 20

for _ in range(LIMIT_ITERATIONS):
    if not talk_to_model():
        break