from google.genai import types
import functions

def call_function(function_call_part, verbose=False):
    available_functions = {
        "get_files_info": functions.get_files_info,
        "get_file_content": functions.get_file_content,
        "run_python_file": functions.run_python_file,
        "write_file": functions.write_file
    }
    function_name = function_call_part.name
    function_args = function_call_part.args

    if verbose:
        print(f"Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}")

    if function_name in available_functions:
        function_result = available_functions[function_name]("./calculator",**function_args)
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={ "result": function_result}
                )
            ]
        )
    else:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"}
                )
            ]
        )
