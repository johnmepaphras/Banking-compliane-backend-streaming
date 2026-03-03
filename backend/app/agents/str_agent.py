from app.orchestrator.state import STRState


def str_agent_node(state: STRState) -> dict:
    """Drafts a formal STR based on the investigation."""
    if not state.get("is_alert"):
        return {"str_report": None}

    # In a full implementation, this would use an LLM similar to the investigator_agent.
    # For now, we will just format a standard template.
    txn = state["transaction_data"]
    summary = state.get("investigation_summary", "No summary provided.")

    report = f"""SUSPICIOUS TRANSACTION REPORT (STR)
-----------------------------------
SUBJECT: {txn["customer_name"]} ({txn["customer_cif"]})
TRANSACTION: {txn["txn_id"]}
AMOUNT: {txn["amount"]} {txn.get("currency", "INR")}
DATE: {txn.get("timestamp")}

PRIMARY OFFENSE: {state.get("alert_type")}
RISK SCORE: {state.get("final_risk_score")}

INVESTIGATOR NOTES:
{summary}

ACTION REQUIRED: Immediate escalation to FIU-IND.
"""
    return {"str_report": report}
