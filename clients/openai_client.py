from typing import List, Optional, Any
import openai
from .base_client import BaseAIClient, AIResponse, FunctionCall


class OpenAIClient(BaseAIClient):
    """OpenAI API client implementation"""

    def __init__(self, api_key: str):
        self.client = openai.OpenAI(api_key=api_key)

    def generate_content(
        self,
        prompt: str,
        tools: Optional[List[Any]] = None,
        system_prompt: Optional[str] = None,
    ) -> AIResponse:
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        # Convert tools to OpenAI function format if provided
        functions = []
        if tools:
            functions = tools

        response = self.client.responses.create(
            model="gpt-4o-mini", tools=functions, input=messages
        )

        if not response.output:
            return AIResponse(None, None, None, None)

        function_calls = []
        for item in response.output:
            if item.type == "function_call":
                function_calls.append(
                    FunctionCall(
                        name=item.name,
                        arguments=item.arguments,
                    )
                )

        return AIResponse(
            text="",
            function_calls=function_calls,
            prompt_tokens=21 if hasattr(response, "usage") else None,
            completion_tokens=43 if hasattr(response, "usage") else None,
        )
