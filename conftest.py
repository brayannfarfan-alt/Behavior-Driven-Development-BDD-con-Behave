import pytest


@pytest.fixture
def user_data():
    return {
        "name":"Juan",
        "job":"developer"
    }