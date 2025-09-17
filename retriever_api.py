import requests

class APIRetriever:
    """Retrieve knowledge from external APIs (example: dummy weather API)."""

    def __init__(self, api_key="demo"):
        self.api_key = api_key
        self.base_url = "https://api.open-meteo.com/v1/forecast"

    def retrieve(self, query: str) -> dict:
        if "weather" not in query.lower():
            return {"api_results": []}
        try:
            params = {"latitude": 52.52, "longitude": 13.41, "current_weather": True}
            resp = requests.get(self.base_url, params=params, timeout=10)
            data = resp.json()
            return {"api_results": data}
        except Exception as e:
            return {"api_results": [], "error": str(e)}
