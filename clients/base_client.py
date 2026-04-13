from abc import ABC, abstractmethod
from typing import List, Optional, Any
from dataclasses import dataclass


@dataclass
class FunctionCall:
    name: str
    arguments: dict


@dataclass
class AIResponse:
    text: Optional[str]
    function_calls: Optional[List[FunctionCall]]
    prompt_tokens: Optional[int]
    completion_tokens: Optional[int]


class BaseAIClient(ABC):
    """Base class for AI API clients"""

    @abstractmethod
    def generate_content(
        self,
        prompt: str,
        tools: Optional[List[Any]] = None,
        system_prompt: Optional[str] = None,
    ) -> AIResponse:
        """Generate content using the AI model"""
        pass
