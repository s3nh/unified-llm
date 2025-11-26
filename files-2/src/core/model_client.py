from typing import Any, Dict, List, Protocol


class ModelClient(Protocol):
    """Generic interface for calling a language model."""

    async def generate(
        self,
        messages: List[Dict[str, Any]],
        **kwargs: Any,
    ) -> Dict[str, Any]:
        """
        messages: list of dicts like:
          {"role": "user" | "system" | "assistant", "content": str}
        returns:
          {"text": str, "raw": any}
        """
        ...