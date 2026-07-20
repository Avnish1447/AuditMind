from typing import Protocol


class Retriever(Protocol):
    """RAG-ready retriever interface for future recommendation evidence lookup."""

    def retrieve(self, query: str, limit: int = 5) -> list[str]: ...


class StubRetriever:
    def retrieve(self, query: str, limit: int = 5) -> list[str]:
        return []
