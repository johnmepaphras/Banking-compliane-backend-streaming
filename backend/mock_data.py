# backend/mock_data.py
import uuid
from backend.models import Customer, Transaction, Alert


def generate_mock_data(session):
    # Scenario 1: TM1.1 High value cash deposit (> 10,00,000)
    c1 = Customer(id=str(uuid.uuid4()), name="Suspicious LLC", risk_score="High")
    t1 = Transaction(
        id=str(uuid.uuid4()), customer_id=c1.id, amount=1500000, type="cash_deposit"
    )
    a1 = Alert(
        id=str(uuid.uuid4()), transaction_id=t1.id, rule_code="TM1.1", status="Pending"
    )

    # Scenario 2: TY1.1 Structuring (just below 10 lakh)
    c2 = Customer(id=str(uuid.uuid4()), name="Jane Structurer", risk_score="Medium")
    t2 = Transaction(
        id=str(uuid.uuid4()), customer_id=c2.id, amount=999000, type="cash_deposit"
    )
    a2 = Alert(
        id=str(uuid.uuid4()), transaction_id=t2.id, rule_code="TY1.1", status="Pending"
    )

    session.add_all([c1, t1, a1, c2, t2, a2])
    session.commit()
