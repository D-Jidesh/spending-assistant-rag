import os

import requests

class BankingApiError(Exception):
    pass

class BankingClient:
    def __init__(self, base_url=None, email=None, password=None, timeout=10):
        self.base_url = (
            base_url or os.getenv("BANKING_API_URL", "http://localhost:8080/api/v1")
        ).rstrip("/")
        self.email = email or os.getenv("BANKING_EMAIL")
        self.password = password or os.getenv("BANKING_PASSWORD")
        self.timeout = timeout
        self._token = None

    def _login(self):
        if not self.email or not self.password:
            raise BankingApiError("Set BANKING_EMAIL and BANKING_PASSWORD in your .env file")
        resp = requests.post(
            f"{self.base_url}/auth/login",
            json={"email": self.email, "password": self.password},
            timeout=self.timeout,
        )
        if resp.status_code != 200:
            raise BankingApiError(f"Login failed with status {resp.status_code}")
        self._token = resp.json()["token"]

    def _get(self, path, params=None):
        if self._token is None:
            self._login()

        def call():
            return requests.get(
                f"{self.base_url}{path}",
                params=params,
                headers={"Authorization": f"Bearer {self._token}"},
                timeout=self.timeout,
            )

        resp = call()
        if resp.status_code in (401, 403):
            self._login()
            resp = call()
        if resp.status_code != 200:
            raise BankingApiError(f"GET {path} failed with status {resp.status_code}")
        return resp.json()

    def get_transactions(self):
        return self._get("/transactions")