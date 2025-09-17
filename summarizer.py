class Summarizer:
    """Summarizes synthesized reasoning into user-friendly output."""

    def summarize(self, reasoning_output: dict) -> str:
        base = reasoning_output.get("synthesized_answer", "")
        if not base:
            return "Sorry, I could not find relevant information."
        return f"Here’s what I found:\n\n{base}"
