# backend/tests/test_setup.py
def test_requirements():
    try:
        import fastapi
        import sqlalchemy
        import pytest

        assert True
    except ImportError:
        assert False, "Dependencies not installed"
