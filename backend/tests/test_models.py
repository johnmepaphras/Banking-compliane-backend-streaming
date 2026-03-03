# backend/tests/test_models.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database.db import Base
from app.database.models import Customer, Transaction, Alert


def test_create_customer_and_transaction():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    Session = sessionmaker(bind=engine)
    session = Session()

    customer = Customer(id="C1", name="John Doe", risk_score="High")
    session.add(customer)
    session.commit()

    tx = Transaction(id="T1", customer_id="C1", amount=1500000, type="cash_deposit")
    alert = Alert(id="A1", transaction_id="T1", alert_type="TM1.1", risk_score=85, risk_level="High", status="Pending")
    session.add(tx)
    session.add(alert)
    session.commit()

    assert session.query(Customer).count() == 1
    assert session.query(Transaction).count() == 1
    assert session.query(Alert).count() == 1
