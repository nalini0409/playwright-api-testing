import requests


class APIClient:
    """Reusable REST API client for API test automation."""

    def __init__(self, base_url: str, headers: dict = None):
        self.base_url = base_url.rstrip("/")
        self.session  = requests.Session()
        self.session.headers.update(headers or {"Content-Type": "application/json"})

    def get(self, endpoint: str, params: dict = None):
        response = self.session.get(f"{self.base_url}/{endpoint}", params=params)
        response.raise_for_status()
        return response

    def post(self, endpoint: str, payload: dict = None):
        response = self.session.post(f"{self.base_url}/{endpoint}", json=payload)
        return response

    def put(self, endpoint: str, payload: dict = None):
        response = self.session.put(f"{self.base_url}/{endpoint}", json=payload)
        return response

    def delete(self, endpoint: str):
        response = self.session.delete(f"{self.base_url}/{endpoint}")
        return response

    def set_auth_token(self, token: str):
        self.session.headers.update({"Authorization": f"Bearer {token}"})
