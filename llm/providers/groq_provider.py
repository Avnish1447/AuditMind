class GroqProvider:
    """Groq chat-completions provider (LLaMA / Mixtral). Not implemented yet."""

    def __init__(self, api_key: str, model: str = "llama-3.1-8b-instant") -> None:
        self.api_key = api_key
        self.model = model

    async def generate(self, prompt: str) -> str:
        # TODO: call the Groq chat completions endpoint with httpx (see the GitHub issue).
        raise NotImplementedError("GroqProvider.generate is not implemented yet")
