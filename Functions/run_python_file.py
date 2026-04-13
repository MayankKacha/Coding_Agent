import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    abs_working_directory = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not abs_file_path.startswith(abs_working_directory):
        raise ValueError("The specified file is outside the working directory.")

    if not os.path.isfile(abs_file_path):
        raise ValueError("The specified path is not a file.")

    if not abs_file_path.endswith(".py"):
        raise ValueError("The specified file is not a Python (.py) file.")

    try:
        final_args = ["python3", abs_file_path]
        final_args.extend(args)
        result = subprocess.run(
            final_args,
            capture_output=True,
            cwd=abs_working_directory,
            timeout=30,
        )
        final_string = f"""
        STDOUT: {result.stdout.decode().strip()}
        STDERR: {result.stderr.decode().strip()}
        RETURN CODE: {result.returncode}
        """
        if result.returncode != 0:
            final_string += f"process exited with code {result.returncode}"
        return final_string
    except subprocess.CalledProcessError as e:
        return f"Error executing file: {e.stderr}"


schema_run_python_file_gemini = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the specified Python (.py) file with optional arguments, Accepts additional CLI args as an optional array, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to run, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional list of arguments to pass to the Python script.",
            ),
        },
    ),
)

run_python_file_schema = {
    "type": "object",
    "properties": {
        "file_path": {
            "type": "string",
            "description": "The file to run, relative to the working directory.",
        },
        "args": {
            "type": "array",
            "items": {"type": "string"},
            "description": "Optional list of arguments to pass to the Python script.",
        },
    },
    "required": ["file_path"],
    "additionalProperties": False,
}

run_python_file_definition = {
    "type": "function",
    "name": "run_python_file",
    "description": "Runs the specified Python (.py) file with optional arguments, Accepts additional CLI args as an optional array, constrained to the working directory.",
    "parameters": run_python_file_schema,
}
