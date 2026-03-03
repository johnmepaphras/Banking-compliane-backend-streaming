from app.utils.mock_data import generate_mock_data
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database.db import Base
from app.database.models import Customer, Transaction, Alert

def test_generate_mock_data():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    Session = sessionmaker(bind=engine)
    session = Session()

    generate_mock_data(session)
    assert session.query(Alert).count() == 10
