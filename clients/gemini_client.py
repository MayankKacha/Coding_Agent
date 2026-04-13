from typing import List, Optional, Any
from google import genai
from google.genai import types
from .base_client import BaseAIClient, AIResponse, FunctionCall
from Functions.get_files_info import schema_get_files_info_gemini
from Functions.get_file_content import schema_get_file_content_gemini
from Functions.write_file import schema_write_file_gemini
from Functions.run_python_file import schema_run_python_file_gemini


class GeminiClient(BaseAIClient):
    """Gemini API client implementation"""

    def __init__(self, api_key: str):
        self.client = genai.Client(api_key=api_key)

    def generate_content(
        self,
        prompt: str,
        tools: Optional[List[Any]] = None,
        system_prompt: Optional[str] = None,
    ) -> AIResponse:
        # Build messages: include system prompt as a system message when provided
        messages = []
        messages.append(types.Content(role="user", parts=[types.Part(text=prompt)]))

        avaialble_functions = types.Tool(
            function_declarations=[
                schema_get_file_content_gemini,
                schema_write_file_gemini,
                schema_run_python_file_gemini,
                schema_get_files_info_gemini,
            ]
        )

        config = types.GenerateContentConfig(
            tools=[avaialble_functions], system_instruction=system_prompt
        )
        response = None
        function_calls = []
        for i in range(20):
            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=messages,
                config=config,
            )

            if response is None:
                return AIResponse(None, None, None, None)

            if hasattr(response, "candidates") and response.candidates:
                for candidate in response.candidates:
                    if candidate.content and candidate.content.parts:
                        for part in candidate.content.parts:
                            if part.function_call:
                                function_calls.append(
                                    FunctionCall(
                                        name=part.function_call.name,
                                        arguments=dict(part.function_call.args),
                                    )
                                )

        return AIResponse(
            text=response.text if hasattr(response, "text") else None,
            function_calls=function_calls,
            prompt_tokens=123,
            completion_tokens=1233,
        )
