import os
import requests
from typing import List, Dict, Any

class MCPService:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://api.context7.com"

    def _make_request(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        headers = {"Authorization": f"Bearer {self.api_key}"}
        url = f"{self.base_url}{endpoint}"
        response = requests.request(method, url, headers=headers, **kwargs)
        response.raise_for_status()
        return response.json()

    def resolve_library_id(self, library_name: str) -> List[Dict[str, Any]]:
        endpoint = "/resolve-library-id"
        params = {"libraryName": library_name}
        return self._make_request("GET", endpoint, params=params)

    def get_library_docs(self, library_id: str, mode: str = "code", page: int = 1, topic: str = None) -> Dict[str, Any]:
        endpoint = "/get-library-docs"
        params = {"context7CompatibleLibraryID": library_id, "mode": mode, "page": page}
        if topic:
            params["topic"] = topic
        return self._make_request("GET", endpoint, params=params)

