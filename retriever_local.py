import os
import json

class LocalRetriever:
    """Retrieve knowledge from local structured/unstructured data."""

    def __init__(self, data_path="data/"):
        self.data_path = data_path

    def retrieve(self, query: str) -> dict:
        # For demo: load local JSON/CSV snippets (expand as needed)
        results = []
        for file in os.listdir(self.data_path):
            if file.endswith(".json"):
                with open(os.path.join(self.data_path, file)) as f:
                    data = json.load(f)
                    for item in data:
                        if query.lower() in json.dumps(item).lower():
                            results.append({"source": file, "content": item})
        return {"local_results": results}
