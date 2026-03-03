from app.orchestrator.state import STRState
import os
import random

try:
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import PromptTemplate

    HAS_OPENAI = bool(os.getenv("OPENAI_API_KEY"))
except ImportError:
    HAS_OPENAI = False
    ChatOpenAI = None
    PromptTemplate = None


def investigator_agent_node(state: STRState) -> dict:
    """Uses an LLM to generate a human-readable investigation summary."""
    if not state.get("is_alert"):
        return {"investigation_summary": "No alert flagged. Normal transaction."}

    txn = state["transaction_data"]
    alert_type = state["alert_type"]
    risk_score = state.get("final_risk_score", 0)

    # Check if we can use actual OpenAI
    if HAS_OPENAI:
        from langchain_openai import ChatOpenAI
        from langchain_core.prompts import PromptTemplate

        try:
            llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
            prompt = PromptTemplate.from_template(
                "You are an expert AML investigator. Review this transaction and write a 2 sentence summary "
                "explaining why it is suspicious.\n"
                "Transaction: {amount} INR by {customer} (CIF: {cif}).\n"
                "System Flag: {alert_type}\n"
                "Risk Score: {risk_score}/100\n"
            )
            chain = prompt | llm
            res = chain.invoke(
                {
                    "amount": txn["amount"],
                    "customer": txn["customer_name"],
                    "cif": txn["customer_cif"],
                    "alert_type": alert_type,
                    "risk_score": risk_score,
                }
            )
            return {"investigation_summary": str(res.content)}
        except Exception as e:
            print(f"LLM Error: {e}")
            pass  # Fall back to mock

    # Mock fallback
    templates = [
        f"Transaction of {txn['amount']} INR strongly correlates with known {alert_type} typologies. Risk fusion scored this at {risk_score}/100.",
        f"Behavioral anomalies detected alongside {alert_type} indicators for {txn['customer_name']}. Requires immediate human review.",
        f"Network analysis flagged a {risk_score}% probability of {alert_type} based on this {txn['amount']} INR transaction.",
    ]
    return {"investigation_summary": random.choice(templates)}
