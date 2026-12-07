import httpx

from clients.base_client import BaseClient

class OperationsClient(BaseClient):
    def __init__(self) -> None:
        super().__init__(base_url="http://localhost:8000")

    def get_operations(self) -> httpx.Response:
        return self.get("/api/v1/operations")

    def create_operation(self, operation: dict) -> httpx.Response:
        return self.post("/api/v1/operations", json=operation)
