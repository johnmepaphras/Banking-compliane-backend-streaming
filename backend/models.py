from sqlalchemy import Column, String, Integer, Float, ForeignKey
from backend.database import Base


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
    id = Column(String, primary_key=True, index=True)
    transaction_id = Column(String, ForeignKey("transactions.id"))
    rule_code = Column(String)
    status = Column(String)
