from app.orchestrator.state import STRState
import random


def monitoring_agent_node(state: STRState) -> dict:
    """Simulates a rule-based monitoring agent."""
    txn = state["transaction_data"]
    # If this transaction is flagged by monitoring, give it a high score
    if txn.get("target_agent") == "Monitoring":
        return {"monitoring_risk": txn.get("expected_risk", 80)}
    return {"monitoring_risk": random.randint(10, 30)}
