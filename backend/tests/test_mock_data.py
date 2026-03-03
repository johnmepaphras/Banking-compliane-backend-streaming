# backend/tests/test_mock_data.py
from backend.mock_data import generate_mock_data
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.database import Base
from backend.models import Customer, Transaction, Alert


def test_generate_mock_data():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    Session = sessionmaker(bind=engine)
    session = Session()

    generate_mock_data(session)

    # Verify TM1.1 scenario (High value cash deposit)
    tm_alert = session.query(Alert).filter_by(rule_code="TM1.1").first()
    assert tm_alert is not None
    assert tm_alert.status == "Pending"

    # Verify TY1.1 scenario (Structuring below 10 lakh)
    ty_alert = session.query(Alert).filter_by(rule_code="TY1.1").first()
    assert ty_alert is not None
