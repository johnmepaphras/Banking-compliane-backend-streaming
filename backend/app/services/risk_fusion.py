from app.orchestrator.state import STRState


def risk_fusion_node(state: STRState) -> dict:
    """Fuses the risk scores from the different agents."""
    monitoring = state.get("monitoring_risk", 0)
    behavior = state.get("behavior_risk", 0)
    network = state.get("network_risk", 0)

    # Simple weighted average
    final_score = int((0.4 * monitoring) + (0.3 * behavior) + (0.3 * network))

    # Ensure it's bounded
    final_score = max(0, min(100, final_score))

    # Make alert generation more sensitive for demo purposes
    is_alert = final_score > 50 or monitoring > 60 or behavior > 60 or network > 60
    alert_type = state["transaction_data"].get("scenario", "Suspicious Activity")

    return {
        "final_risk_score": final_score,
        "alert_type": alert_type,
        "is_alert": is_alert,
    }
