from sqlalchemy import Column, String, Integer, Float, ForeignKey
from app.database.db import Base


class Customer(Base):
    __tablename__ = "customers"
    id = Column(String, primary_key=True, index=True)
    name = Column(String)
    risk_score = Column(String)


class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(String, primary_key=True, index=True)
    customer_id = Column(String, ForeignKey("customers.id"))
    amount = Column(Float)
    type = Column(String)


class Alert(Base):
    __tablename__ = "alerts"

    # Matching the UI needs
    id = Column(String, primary_key=True, index=True)  # Will map to alert_id
    transaction_id = Column(String, ForeignKey("transactions.id"))
    customer_name = Column(String)
    customer_cif = Column(String)
    alert_type = Column(String)
    amount = Column(Float)
    currency = Column(String, default="INR")
    risk_score = Column(Integer)
    risk_level = Column(String)
    assigned_to_name = Column(String)
    assigned_to_initials = Column(String)
    status = Column(String)
    last_updated = Column(String)

    # LangGraph Outputs
    investigation_summary = Column(String, nullable=True)
    str_report = Column(String, nullable=True)
