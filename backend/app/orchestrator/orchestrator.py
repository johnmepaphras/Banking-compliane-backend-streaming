from app.orchestrator.state import STRState
from typing import TypedDict
import uuid
import random
from datetime import datetime

# Import the nodes
from app.agents.monitoring_agent import monitoring_agent_node
from app.agents.behavioral_agent import behavioral_agent_node
from app.agents.network_agent import network_agent_node
from app.services.risk_fusion import risk_fusion_node
from app.agents.investigator_agent import investigator_agent_node
from app.agents.str_agent import str_agent_node

from langgraph.graph import StateGraph, START, END
from app.utils.mock_data import INVESTIGATORS


def prepare_alert_data_node(state: STRState) -> dict:
    """Formats the state into the exact payload the UI expects."""
    if not state.get("is_alert"):
        return {"alert_data": None}

    txn = state["transaction_data"]
    risk_score = state.get("final_risk_score", 0)
    risk_level = "High" if risk_score >= 75 else ("Med" if risk_score >= 40 else "Low")
    investigator = random.choice(INVESTIGATORS)

    alert_data = {
        "id": f"AML-{datetime.now().year}-{random.randint(1000, 99999)}",
        "transaction_id": txn["txn_id"],
        "customer_name": txn["customer_name"],
        "customer_cif": txn["customer_cif"],
        "alert_type": state.get("alert_type", "Suspicious Activity"),
        "amount": txn["amount"],
        "currency": "INR",
        "risk_score": risk_score,
        "risk_level": risk_level,
        "assigned_to_name": investigator["name"],
        "assigned_to_initials": investigator["initials"],
        "status": "Open",  # New alerts are Open
        "last_updated": datetime.now().strftime("%Y-%m-%d, %I:%M %p"),
        "investigation_summary": state.get("investigation_summary"),
        "str_report": state.get("str_report"),
    }
    return {"alert_data": alert_data}


def check_alert(state: STRState) -> str:
    """Conditional edge router: Should we investigate or just END?"""
    if state.get("is_alert"):
        return "investigator"
    return "end"


def create_str_graph():
    """Builds and compiles the LangGraph state machine."""
    workflow = StateGraph(STRState)

    # Add nodes
    workflow.add_node("monitoring", monitoring_agent_node)
    workflow.add_node("behavioral", behavioral_agent_node)
    workflow.add_node("network", network_agent_node)
    workflow.add_node("fusion", risk_fusion_node)
    workflow.add_node("investigator", investigator_agent_node)
    workflow.add_node("str_drafter", str_agent_node)
    workflow.add_node("prepare_alert", prepare_alert_data_node)

    # Sequential processing to keep state clean without complex fan-in
    workflow.add_edge(START, "monitoring")
    workflow.add_edge("monitoring", "behavioral")
    workflow.add_edge("behavioral", "network")
    workflow.add_edge("network", "fusion")

    # Conditional routing after fusion
    workflow.add_conditional_edges(
        "fusion", check_alert, {"investigator": "investigator", "end": END}
    )

    # Sequential path for an alert
    workflow.add_edge("investigator", "str_drafter")
    workflow.add_edge("str_drafter", "prepare_alert")
    workflow.add_edge("prepare_alert", END)

    return workflow.compile()
