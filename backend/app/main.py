import asyncio
import json
import random
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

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
    await asyncio.sleep(2)
    while True:
        try:
            # 1-2 alerts per batch
            batch_size = random.randint(1, 2)

            for _ in range(batch_size):
                txn = generate_scenario_transaction()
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
                    except Exception as db_err:
                        print(f"DB Error: {db_err}")
                    finally:
                        db.close()

                    # Transform for frontend before yielding
                    frontend_alert = alert_data.copy()
                    frontend_alert["alert_id"] = frontend_alert.pop("id")
                    frontend_alert["assigned_to"] = {
                        "name": frontend_alert.pop("assigned_to_name"),
                        "initials": frontend_alert.pop("assigned_to_initials"),
                    }

                    yield f"data: {json.dumps(frontend_alert)}\n\n"

                    # Small delay between alerts in the same batch
                    await asyncio.sleep(0.5)

        except Exception as e:
            print(f"Error in stream: {e}")

        # Wait 15-20 seconds before the next batch
        await asyncio.sleep(random.randint(15, 20))


@app.get("/api/stream")
async def stream_alerts():
    return StreamingResponse(event_stream(), media_type="text/event-stream")
