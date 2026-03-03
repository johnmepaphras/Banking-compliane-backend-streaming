from app.orchestrator.state import STRState
import random


def behavioral_agent_node(state: STRState) -> dict:
    """Simulates an ML model detecting unusual behaviors."""
    txn = state["transaction_data"]
    if txn.get("target_agent") == "Behavioral":
        return {"behavior_risk": txn.get("expected_risk", 70)}
    return {"behavior_risk": random.randint(10, 40)}
