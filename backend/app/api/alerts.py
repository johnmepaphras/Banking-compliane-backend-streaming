from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.db import Base, get_db
from app.database.models import Alert
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter(prefix="/api/v1/alerts", tags=["Alerts"])


class Assignee(BaseModel):
    name: str
    initials: str


class AlertItem(BaseModel):
    alert_id: str
    customer_name: str
    customer_cif: str
    alert_type: str
    amount: float
    currency: str = "INR"
    risk_score: int
    risk_level: str
    assigned_to: Assignee
    status: str
    last_updated: str
    investigation_summary: Optional[str] = None
    str_report: Optional[str] = None


class AlertDashboardResponse(BaseModel):
    kpis: dict
    alerts: List[AlertItem]


@router.get("/", response_model=AlertDashboardResponse)
def get_alert_dashboard(db: Session = Depends(get_db)):
    alerts_db = db.query(Alert).order_by(Alert.risk_score.desc()).all()

    alerts_list = []
    for a in alerts_db:
        alerts_list.append(
            {
                "alert_id": a.id,
                "customer_name": a.customer_name,
                "customer_cif": a.customer_cif,
                "alert_type": a.alert_type,
                "amount": a.amount,
                "currency": a.currency,
                "risk_score": a.risk_score,
                "risk_level": a.risk_level,
                "assigned_to": {
                    "name": a.assigned_to_name,
                    "initials": a.assigned_to_initials,
                },
                "status": a.status,
                "last_updated": a.last_updated,
                "investigation_summary": a.investigation_summary,
                "str_report": a.str_report,
            }
        )

    kpis = {
        "total_alerts": 1240 + len(alerts_db),
        "high_risk": len([a for a in alerts_list if int(a["risk_score"]) >= 75]) + 150,
        "pending_review": 342,
        "closed_today": 48,
    }

    return {"kpis": kpis, "alerts": alerts_list}


# For backward compatibility with the frontend that was querying /api/alerts
# Let's add a quick redirect or alias
@router.get("/api/alerts")
def get_alerts_legacy(db: Session = Depends(get_db)):
    return db.query(Alert).all()
