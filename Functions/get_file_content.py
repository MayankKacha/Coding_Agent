import os
from google.genai import types

MAX_CHARS = 10000  # Define a maximum character limit for file content


def get_file_content(working_directory, file_path):
    abs_working_directory = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not abs_file_path.startswith(abs_working_directory):
        raise ValueError("The specified file is outside the working directory.")

    if not os.path.isfile(abs_file_path):
        raise ValueError("The specified path is not a file.")

    try:
        file_content_str = ""
        with open(abs_file_path, "r") as file:
            file_content_str = file.read(MAX_CHARS)
            if len(file_content_str) >= MAX_CHARS:
                file_content_str += "\n\n[Content truncated due to size limit.]"
        return file_content_str
    except Exception as e:
        return f"Error reading file: {e}"


schema_get_file_content_gemini = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the contents of the give file as a string, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file from working directory.",
            ),
        },
    ),
)
get_file_content_schema = {
    "type": "object",
    "properties": {
        "file_path": {
            "type": "string",
            "description": "The path to the file from working directory.",
        }
    },
    "required": ["file_path"],
    "additionalProperties": False,
}

get_file_content_definition = {
    "type": "function",
    "name": "get_file_content",
    "description": "Gets the contents of the give file as a string, constrained to the working directory.",
    "parameters": get_file_content_schema,
}
