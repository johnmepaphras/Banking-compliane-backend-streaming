import asyncio
import json
import random
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from datetime import datetime

from app.database.db import Base, engine, SessionLocal, get_db
from app.database.models import Alert
from app.utils.mock_data import generate_mock_data, generate_scenario_transaction
from app.orchestrator.orchestrator import create_str_graph
from app.api import alerts

app = FastAPI(title="STR Demo Application")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(alerts.router)

str_graph = create_str_graph()


@app.on_event("startup")
def startup_event():
    db = SessionLocal()
    if db.query(Alert).count() == 0:
        generate_mock_data(db)
    db.close()


async def event_stream():
    await asyncio.sleep(2)  # Initial delay for startup
    while True:
        alerts_in_batch = 0
        target_batch_size = random.randint(1, 2)

        print(
            f"[{datetime.now().strftime('%H:%M:%S')}] Starting new batch (target: {target_batch_size} alerts)..."
        )

        while alerts_in_batch < target_batch_size:
            try:
                txn = generate_scenario_transaction()
                # Add logging for transaction and initial risk scores
                print(
                    f"[{datetime.now().strftime('%H:%M:%S')}] Processing Txn {txn['txn_id']} for {txn['customer_name']} (Scenario: {txn['scenario']})"
                )

                final_state = await str_graph.ainvoke({"transaction_data": txn})
                alert_data = final_state.get("alert_data")

                if alert_data:
                    db = SessionLocal()
                    try:
                        if (
                            not db.query(Alert)
                            .filter(Alert.id == alert_data["id"])
                            .first()
                        ):
                            alert = Alert(**alert_data)
                            db.add(alert)
                            db.commit()
                            alerts_in_batch += 1
                            print(
                                f"[{datetime.now().strftime('%H:%M:%S')}] Alert generated: {alert_data['id']} (Risk: {alert_data['risk_score']})"
                            )
                    except Exception as db_err:
                        print(
                            f"[{datetime.now().strftime('%H:%M:%S')}] DB Error: {db_err}"
                        )
                    finally:
                        db.close()

                    frontend_alert = alert_data.copy()
                    frontend_alert["alert_id"] = frontend_alert.pop("id")
                    frontend_alert["assigned_to"] = {
                        "name": frontend_alert.pop("assigned_to_name"),
                        "initials": frontend_alert.pop("assigned_to_initials"),
                    }
                    yield f"data: {json.dumps(frontend_alert)}\n\n"
                    await asyncio.sleep(
                        0.5
                    )  # Small delay between alerts in the same batch
                else:
                    print(
                        f"[{datetime.now().strftime('%H:%M:%S')}] No alert generated for Txn {txn['txn_id']}. Retrying..."
                    )
                    # If no alert is generated, we still count it towards the batch to avoid infinite loops
                    # alerts_in_batch += 1 # Or, uncomment this if you want to force through even non-alerts as part of the batch generation quota.

            except Exception as e:
                print(
                    f"[{datetime.now().strftime('%H:%M:%S')}] Error in stream processing: {e}"
                )
                # If an error occurs, we still want to move to the next batch cycle
                break

        print(
            f"[{datetime.now().strftime('%H:%M:%S')}] Batch complete. Waiting for next cycle..."
        )
        await asyncio.sleep(random.randint(5, 8))


@app.get("/api/stream")
async def stream_alerts():
    return StreamingResponse(event_stream(), media_type="text/event-stream")
