import pytest
from clients.operations_client import OperationsClient

@pytest.fixture
def operation_data() -> dict:
    return {
        "debit": 800.0,
        "credit": None,
        "category": "Food",
        "description": "Обед в кафе",
        "transactionDate": "2026-12-03"
    }

@pytest.fixture
def operations_client() -> OperationsClient:
    return OperationsClient()