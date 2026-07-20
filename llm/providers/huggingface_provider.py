class HuggingFaceProvider:
    """Provider interface for local/open Hugging Face models such as Gemma, LLaMA, Mixtral, and Phi-3."""

    def __init__(self, model_name: str = "microsoft/Phi-3-mini-4k-instruct") -> None:
        self.model_name = model_name

    def generate(self, prompt: str) -> str:
        # TODO: load a local transformers pipeline or route to Hugging Face inference.
        return f"Generated local explanation with {self.model_name}: {prompt[:120]}"
