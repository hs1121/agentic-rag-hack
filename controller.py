from retriever_local import LocalRetriever
from retriever_web import WebRetriever
from retriever_api import APIRetriever
from reasoner import Reasoner
from summarizer import Summarizer
from verifier import Verifier

class Controller:
    """Main orchestrator for the Agentic RAG pipeline."""

    def __init__(self):
        self.local_retriever = LocalRetriever(data_path="data/")
        self.web_retriever = WebRetriever()
        self.api_retriever = APIRetriever()
        self.reasoner = Reasoner()
        self.summarizer = Summarizer()
        self.verifier = Verifier()

    def handle_query(self, query: str) -> str:
        # Step 1: Retrieve from multiple sources
        retrieved = {}
        retrieved.update(self.local_retriever.retrieve(query))
        retrieved.update(self.web_retriever.retrieve(query))
        retrieved.update(self.api_retriever.retrieve(query))

        # Step 2: Reasoning
        reasoning_output = self.reasoner.reason(query, retrieved)

        # Step 3: Summarization
        summary = self.summarizer.summarize(reasoning_output)

        # Step 4: Verification
        final_answer = self.verifier.verify(summary, retrieved)

        return final_answer


if __name__ == "__main__":
    controller = Controller()
    print("Agentic RAG Knowledge Assistant (Cypher 2025)")
    while True:
        q = input("\nAsk a question (or 'exit'): ")
        if q.lower() == "exit":
            break
        print("\n" + controller.handle_query(q))
