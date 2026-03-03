import random
import uuid
from datetime import datetime, timedelta

INVESTIGATORS = [
    {"name": "Rahul", "initials": "RA"},
    {"name": "Priya", "initials": "PS"},
    {"name": "Arjun", "initials": "AM"},
    {"name": "Sunita", "initials": "SP"},
]

STATUSES = ["Open", "Escalated", "Under Review", "Closed"]

AGENT_USE_CASES = [
    # Monitoring Agent
    {"type": "Sanctions Match", "agent": "Monitoring", "min_risk": 90, "max_risk": 99},
    {"type": "PEP Detected", "agent": "Monitoring", "min_risk": 75, "max_risk": 85},
    {"type": "Structuring", "agent": "Monitoring", "min_risk": 70, "max_risk": 85},
    # Behavioral Agent
    {
        "type": "Unusual Cash Deposits",
        "agent": "Behavioral",
        "min_risk": 60,
        "max_risk": 95,
    },
    {"type": "Velocity Breach", "agent": "Behavioral", "min_risk": 65, "max_risk": 80},
    {
        "type": "Dormant Account Activity",
        "agent": "Behavioral",
        "min_risk": 50,
        "max_risk": 70,
    },
    {
        "type": "Geographic Anomaly",
        "agent": "Behavioral",
        "min_risk": 40,
        "max_risk": 70,
    },
    # Network Agent
    {"type": "Round-Tripping", "agent": "Network", "min_risk": 75, "max_risk": 90},
    {"type": "Third-Party Funding", "agent": "Network", "min_risk": 55, "max_risk": 75},
]

INDIAN_FIRST_NAMES = [
    "Rahul",
    "Priya",
    "Amit",
    "Sneha",
    "Vikram",
    "Anjali",
    "Raj",
    "Deepa",
    "Sanjay",
    "Kavita",
    "Arjun",
    "Meera",
    "Karan",
    "Pooja",
    "Rohan",
]
INDIAN_LAST_NAMES = [
    "Sharma",
    "Patel",
    "Singh",
    "Reddy",
    "Nair",
    "Iyer",
    "Gupta",
    "Joshi",
    "Desai",
    "Kumar",
    "Menon",
    "Bose",
    "Chawla",
    "Verma",
    "Trivedi",
]
BUSINESS_SUFFIXES = [
    "Private Limited",
    "Enterprises",
    "& Sons",
    "Corp",
    "Industries",
    "Trading Co.",
    "Logistics",
    "Ventures",
    "Holdings",
    "Group",
]


def generate_dynamic_account():
    # 30% chance to be a business, 70% chance to be an individual
    is_business = random.random() < 0.3

    if is_business:
        name = f"{random.choice(INDIAN_LAST_NAMES)} {random.choice(BUSINESS_SUFFIXES)}"
    else:
        name = f"{random.choice(INDIAN_FIRST_NAMES)} {random.choice(INDIAN_LAST_NAMES)}"

    # Generate a deterministic but random-looking CIF based on the name hash
    # so the same mocked person gets the same CIF if they appear twice.
    name_hash = abs(hash(name)) % 100000
    cif = f"CIF-00-{name_hash:05d}"

    return name, cif


def generate_scenario_transaction():
    """Generates a raw transaction representing a specific fraud scenario to trigger LangGraph agents."""
    use_case = random.choice(AGENT_USE_CASES)
    amount = random.randint(100000, 5000000)
    customer_name, customer_cif = generate_dynamic_account()

    return {
        "txn_id": f"TXN-{uuid.uuid4().hex[:8].upper()}",
        "customer_name": customer_name,
        "customer_cif": customer_cif,
        "amount": amount,
        "currency": "INR",
        "timestamp": datetime.now().isoformat(),
        # Internal fields to tell LangGraph what to flag (mocking external signal)
        "scenario": use_case["type"],
        "target_agent": use_case["agent"],
        "expected_risk": random.randint(use_case["min_risk"], use_case["max_risk"]),
    }


def generate_mock_data(session):
    """Generates initial data to populate the DB matching the UI exactly."""
    from app.database.models import Alert

    alerts = []
    for i in range(10):
        txn = generate_scenario_transaction()
        investigator = random.choice(INVESTIGATORS)
        risk_level = (
            "High"
            if txn["expected_risk"] >= 75
            else ("Med" if txn["expected_risk"] >= 40 else "Low")
        )

        minutes_ago = random.randint(10, 2880)
        last_updated = datetime.now() - timedelta(minutes=minutes_ago)

        a = Alert(
            id=f"AML-2024-{random.randint(800, 999):03d}-{i}",
            transaction_id=txn["txn_id"],
            customer_name=txn["customer_name"],
            customer_cif=txn["customer_cif"],
            alert_type=txn["scenario"],
            amount=txn["amount"],
            currency="INR",
            risk_score=txn["expected_risk"],
            risk_level=risk_level,
            assigned_to_name=investigator["name"],
            assigned_to_initials=investigator["initials"],
            status=random.choice(STATUSES),
            last_updated=last_updated.strftime("%Y-%m-%d, %I:%M %p"),
            investigation_summary="This alert was automatically detected via Agentic AI matching patterns typical of "
            + txn["scenario"],
        )
        alerts.append(a)

    session.add_all(alerts)
    session.commit()
