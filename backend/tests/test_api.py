from fastapi.testclient import TestClient
from app.main import app
from app.database.db import Base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import get_db

client = TestClient(app)

from sqlalchemy.pool import StaticPool

engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)


def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


def test_get_alerts():
    response = client.get("/api/v1/alerts/")
    assert response.status_code == 200
    data = response.json()
    assert "alerts" in data
    assert "kpis" in data
