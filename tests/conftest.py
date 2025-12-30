import pytest
import requests


@pytest.fixture
def base_url():
    return "https://serverest.dev"


@pytest.fixture
def default_user():
    return {
        "nome": "Gabriel Test",
        "email": "gabriel.test@example.com",
        "password": "teste",
        "administrador": "true"
    }
