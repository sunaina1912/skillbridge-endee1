import requests
from typing import List, Dict, Any
from .config import settings

class EndeeClient:
    def __init__(self):
        self.base_url = settings.ndee_host.rstrip("/")
        self.collection = settings.ndee_collection

def create_collection(self, dimension: int):
    """
    Endee may auto-create collections on first upsert.
    If the endpoint returns 405/409, we simply continue.
    """
    try:
        payload = {
            "name": self.collection,
            "dimension": dimension,
            "distance": "cosine",
        }
        resp = requests.post(f"{self.base_url}/v1/collections", json=payload, timeout=30)
        resp.raise_for_status()
        return resp.json()
    except requests.exceptions.HTTPError as e:
        if e.response.status_code in (405, 409, 400):
            print(f"ℹ️  Collection ‘{self.collection}’ will be auto-created on upsert (or already exists).")
            return {}
        else:
            raise

    def upsert(self, vectors: List[Dict[str, Any]]):
        """
        Insert or update vectors in the collection.
        """
        payload = {"vectors": vectors}
        resp = requests.post(
            f"{self.base_url}/v1/collections/{self.collection}/vectors:upsert",
            json=payload,
            timeout=60
        )
        resp.raise_for_status()
        return resp.json()

    def search(self, embedding: List[float], filters: Dict[str, Any], top_k: int):
        """
        Search for top_k matches in the collection using an embedding vector.
        """
        payload = {
            "vector": embedding,
            "top_k": top_k,
            "filter": filters
        }
        resp = requests.post(
            f"{self.base_url}/v1/collections/{self.collection}/query",
            json=payload,
            timeout=30
        )
        resp.raise_for_status()
        return resp.json().get("matches", [])