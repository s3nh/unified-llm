from typing import Any, Dict, List
import asyncio
import os

from vertexai import init as vertex_init
from vertexai.generative_models import GenerativeModel


class GeminiFlashClient:
    """Simple wrapper around Gemini 1.5 Flash with a chat-like interface."""

    def __init__(
        self,
        project: str | None = None,
        location: str | None = None,
        model_name: str = "gemini-1.5-flash",
        temperature: float = 0.3,
        max_output_tokens: int = 1024,
    ):
        project = project or os.environ.get("GOOGLE_CLOUD_PROJECT")
        location = location or os.environ.get("GOOGLE_CLOUD_LOCATION", "us-central1")
        if not project:
            raise ValueError("GCP project must be provided (arg or GOOGLE_CLOUD_PROJECT env).")

        vertex_init(project=project, location=location)
        self.model = GenerativeModel(model_name)
        self.temperature = temperature
        self.max_output_tokens = max_output_tokens

    async def generate(
        self,
        messages: List[Dict[str, Any]],
        **kwargs: Any,
    ) -> Dict[str, Any]:
        """messages: [{'role': 'system'|'user'|'assistant', 'content': str}, ...]"""
        system_instructions = []
        contents = []

        for m in messages:
            role = m["role"]
            content = str(m["content"])
            if role == "system":
                system_instructions.append(content)
            elif role == "user":
                contents.append({"role": "user", "parts": [content]})
            elif role == "assistant":
                contents.append({"role": "model", "parts": [content]})

        gen_config = dict(
            temperature=self.temperature,
            max_output_tokens=self.max_output_tokens,
        )
        gen_config.update(kwargs)

        def _blocking_call():
            return self.model.generate_content(
                contents=contents,
                generation_config=gen_config,
                system_instruction="\n\n".join(system_instructions) if system_instructions else None,
            )

        loop = asyncio.get_event_loop()
        resp = await loop.run_in_executor(None, _blocking_call)
        text = getattr(resp, "text", str(resp))
        return {"text": text, "raw": resp}