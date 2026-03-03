from app.orchestrator.state import STRState
import random


def network_agent_node(state: STRState) -> dict:
    """Simulates a graph database query detecting multi-hop relationships."""
    txn = state["transaction_data"]
    if txn.get("target_agent") == "Network":
        return {"network_risk": txn.get("expected_risk", 75)}
    return {"network_risk": random.randint(5, 25)}
