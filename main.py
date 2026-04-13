import os
from dotenv import load_dotenv
import sys
from typing import Optional
from clients.gemini_client import GeminiClient
from clients.openai_client import OpenAIClient
from clients.base_client import BaseAIClient
from Functions.get_files_info import (
    schema_get_files_info_gemini,
    get_files_info_definition,
)
from Functions.get_file_content import (
    schema_get_file_content_gemini,
    get_file_content_definition,
)
from Functions.write_file import schema_write_file_gemini, write_file_definition
from Functions.run_python_file import (
    schema_run_python_file_gemini,
    run_python_file_definition,
)
from call_function import call_function


def get_ai_client() -> Optional[BaseAIClient]:
    """Get the appropriate AI client based on environment variables"""
    gemini_key = os.environ.get("GEMINI_API_KEY")
    openai_key = os.environ.get("OPENAI_API_KEY")

    if gemini_key:
        return GeminiClient(api_key=gemini_key)
    elif openai_key:
        return OpenAIClient(api_key=openai_key)
    return None


def main():
    load_dotenv()

    client = get_ai_client()  # Gemini
    if client is None:
        print(
            "No API keys found. Please set either GEMINI_API_KEY or OPENAI_API_KEY in your .env file."
        )
        sys.exit(1)

    if len(sys.argv) < 2:
        print("Please provide a prompt as a command-line argument.")
        sys.exit(1)

    verbose_flag = len(sys.argv) == 3 and sys.argv[2] == "--verbose"
    prompt = sys.argv[1]

    system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Write or overwrite files
- Run Python scripts with optional arguments

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

    available_functions = [
        get_file_content_definition,
        write_file_definition,
        get_file_content_definition,
    ]

    response = client.generate_content(
        prompt=prompt, tools=available_functions, system_prompt=system_prompt
    )

    if response.function_calls:
        for function_call in response.function_calls:
            print("Function Call Detected:")
            print(f"  Name: {function_call.name}")
            print(f"  Arguments: {function_call.arguments}")
            result = call_function(function_call)
            print(f"  Result: {result}")
    elif response.text:
        print(response.text)
    else:
        print("No response text or function calls received from the API.")

    if verbose_flag and (
        response.prompt_tokens is not None or response.completion_tokens is not None
    ):
        print(prompt)
        if response.prompt_tokens is not None:
            print(f"Prompt Tokens: {response.prompt_tokens}")
        if response.completion_tokens is not None:
            print(f"Response/Completion Tokens: {response.completion_tokens}")


if __name__ == "__main__":
    main()
