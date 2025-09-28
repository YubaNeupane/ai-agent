from google.genai import types
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file


def call_function(function_call_part, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")

    functionName = function_call_part.name
    args = dict(function_call_part.args)
    args["working_directory"] = "./calculator"
    functionResult = None
    match functionName:
        case "get_files_info":
            functionResult = get_files_info(**args)
            
        case "run_python_file":
            functionResult = run_python_file(**args)

        case "get_file_content":
            functionResult = get_file_content(**args)

        case "write_file":
            functionResult = write_file(**args)
        case _:
            return types.Content(
                role="tool",
                parts=[
                    types.Part.from_function_response(
                        name=function_call_part.name,
                        response={"error": f"Unknown function: {function_call_part.name}"},
                    )
                ],
            )
    
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=functionName,
                response={"result": functionResult},
            )
        ],
    ) 