import os
from google.genai import types


def write_file(working_directory, file_path, content):
    # Create project directory if it doesn't exist
    abs_working_directory = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not abs_file_path.startswith(abs_working_directory):
        raise ValueError("The specified file is outside the working directory.")
    parent_dir = os.path.dirname(abs_file_path)
    if not os.path.isdir(parent_dir):
        try:
            os.makedirs(parent_dir)
        except OSError as e:
            if not os.path.isdir(parent_dir):
                raise ValueError(f"Failed to create directory: {parent_dir}") from e

    # Define the full path for the file
    file_path = os.path.join(working_directory, file_path)

    # Write content to the file
    with open(abs_file_path, "w") as file:
        file.write(content)

    return f"File '{file_path}' written successfully in project '{working_directory}'."


schema_write_file_gemini = types.FunctionDeclaration(
    name="write_file",
    description="Overwrites or creates the specified file with the given content, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to file to write.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file.",
            ),
        },
    ),
)

write_file_schema = {
    "type": "object",
    "properties": {
        "file_path": {
            "type": "string",
            "description": "The path to the file to write.",
        },
        "content": {
            "type": "string",
            "description": "The content to write to the file.",
        },
    },
    "required": ["file_path", "content"],
    "additionalProperties": False,
}

write_file_definition = {
    "type": "function",
    "name": "write_file",
    "description": "Overwrites or creates the specified file with the given content, constrained to the working directory.",
    "parameters": write_file_schema,
}
