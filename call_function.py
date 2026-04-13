import json
from Functions.get_files_info import get_files_info
from Functions.get_file_content import get_file_content
from Functions.write_file import write_file
from Functions.run_python_file import run_python_file
from google.genai import types


working_directory = "."


def call_function(function_call_part, verbose=False):
    if verbose:
        print("Function Call Detected:")
        print(f"  Name: {function_call_part.name}")
        print(f"  Arguments: {function_call_part.args}")
    result = ""
    if function_call_part.name == "get_files_info":
        args = function_call_part.args.copy()
        args["working_directory"] = working_directory
        result = get_files_info(**args)
        # print(result)
    elif function_call_part.name == "get_file_content":
        result = get_file_content(working_directory, **function_call_part.arguments)
    elif function_call_part.name == "write_file":
        result = write_file(working_directory, **function_call_part.args)
    elif function_call_part.name == "run_python_file":
        result = run_python_file(working_directory, **function_call_part.args)

    if result != "":
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"result": result},
                )
            ],
        )
    else:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"error": f"Unknown function: {function_call_part.name}"},
                )
            ],
        )
