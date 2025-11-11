"""Test Configuration and Fixtures"""
import pytest


@pytest.fixture(scope="session")
def test_settings():
    """Provide test settings"""
    from app.settings import Settings
    return Settings()
