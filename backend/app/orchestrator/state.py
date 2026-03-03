from typing import TypedDict, Dict, Any, Optional


class STRState(TypedDict):
    """The shared state between all agents in the LangGraph workflow."""

    transaction_data: Dict[str, Any]

    # Agent Outputs
    monitoring_risk: int
    behavior_risk: int
    network_risk: int

    # Fused Result
    final_risk_score: int
    alert_type: str
    is_alert: bool

    # LLM Generated outputs
    investigation_summary: Optional[str]
    str_report: Optional[str]
    is_compliant: Optional[bool]

    # Output intended for the UI/Database
    alert_data: Optional[Dict[str, Any]]
