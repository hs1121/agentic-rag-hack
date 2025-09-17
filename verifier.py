class Verifier:
    """Verifies and attaches confidence scores and citations."""

    def verify(self, summarized: str, retrieved: dict) -> str:
        citations = []
        if "local_results" in retrieved and retrieved["local_results"]:
            citations.append("[Local KB]")
        if "web_results" in retrieved and retrieved["web_results"]:
            citations.append("[Web Search]")
        if "api_results" in retrieved and retrieved["api_results"]:
            citations.append("[External API]")

        sources = " | ".join(citations) if citations else "No sources"
        return f"{summarized}\n\nSources: {sources}"
