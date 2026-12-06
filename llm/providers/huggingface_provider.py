class HuggingFaceProvider:
    """Provider for local/open Hugging Face models such as Gemma, LLaMA, Mixtral, Phi-3."""

    def __init__(self, model_name: str = "microsoft/Phi-3-mini-4k-instruct") -> None:
        self.model_name = model_name

    def generate(self, prompt: str) -> str:
        # TODO: load a local transformers pipeline or route to Hugging Face inference.
        raise NotImplementedError("HuggingFaceProvider.generate is not implemented yet")
