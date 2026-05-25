"""MiMo LLM client for reasoning tasks."""
import requests
from typing import Optional


class MiMoClient:
    """Client for MiMo reasoning model API."""

    def __init__(self, model: str = "mimo-7b-rl", api_base: str = "http://localhost:8000/v1"):
        self.model = model
        self.api_base = api_base.rstrip("/")
        self.session = requests.Session()

    def reason(self, prompt: str, system: str = "", temperature: float = 0.3,
               max_tokens: int = 4096) -> str:
        """Send a reasoning request to MiMo."""
        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})

        response = self.session.post(
            f"{self.api_base}/chat/completions",
            json={
                "model": self.model,
                "messages": messages,
                "temperature": temperature,
                "max_tokens": max_tokens,
            },
            timeout=120,
        )
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]

    def batch_reason(self, prompts: list[str], system: str = "") -> list[str]:
        """Process multiple prompts sequentially."""
        return [self.reason(p, system=system) for p in prompts]
