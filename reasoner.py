class Reasoner:
    """Performs reasoning and synthesis over retrieved content."""

    def reason(self, query: str, retrieved: dict) -> dict:
        reasoning_steps = []
        synthesized_answer = ""

        # Step 1: Collect local, web, api info
        reasoning_steps.append("Collected results from local, web, and API retrievers.")
        local = retrieved.get("local_results", [])
        web = retrieved.get("web_results", [])
        api = retrieved.get("api_results", [])

        # Step 2: Simple synthesis strategy
        if local:
            synthesized_answer += f"From local data: {local[0]['content']}\n"
        if web:
            synthesized_answer += f"From web: {web[0]['title']} ({web[0]['url']})\n"
        if api:
            synthesized_answer += f"From API: {api}\n"

        reasoning_steps.append("Synthesized answer from all sources.")

        return {
            "reasoning_steps": reasoning_steps,
            "synthesized_answer": synthesized_answer.strip()
        }
