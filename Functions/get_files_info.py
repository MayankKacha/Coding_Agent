import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    abs_working_directory = os.path.abspath(working_directory)
    abs_directory = os.path.abspath(os.path.join(working_directory, directory))

    if not abs_directory.startswith(abs_working_directory):
        raise ValueError("The specified directory is outside the working directory.")
    contents = os.listdir(abs_directory)
    final_response = ""
    for content in contents:
        abs_content_path = os.path.join(abs_directory, content)
        # rel_content_path = os.path.relpath(abs_content_path, abs_working_directory)
        is_dir = os.path.isdir(abs_content_path)
        size = os.path.getsize(abs_content_path) if not is_dir else None
        final_response += f"Path: {abs_content_path}\n"
        final_response += f"Type: {'Directory' if is_dir else 'File'}\n"
        if size is not None:
            final_response += f"Size: {size} bytes\n"
        final_response += "\n"
        # if is_dir:
        #     final_response += get_files_info(working_directory, abs_content_path)
    return final_response


schema_get_files_info_gemini = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

get_files_info_schema = {
    "type": "object",
    "properties": {
        "working_directory": {
            "type": "string",
            "description": "The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
        }
    },
    "required": [],
    "additionalProperties": False,
}

get_files_info_definition = {
    "type": "function",
    "name": "get_files_info",
    "description": "Lists files in the specified directory along with their sizes, constrained to the working directory.",
    "parameters": get_files_info_schema,
}
