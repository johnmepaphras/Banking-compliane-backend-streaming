# STR Demo Application Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build a complete STR (Suspicious Transaction Report) demo application with a FastAPI backend, a React frontend, and a mock data generator that demonstrates the fraud rules (TM1.1, TY1.1, WL1.1).

**Architecture:** A FastAPI REST API backend with SQLite (for demo simplicity) serving the frontend. The backend will include a mock data generator and a simplified rule engine to detect suspicious transactions. The React TypeScript frontend (using Vite and Tailwind) will display a dashboard of alerts, customers, and transactions.

**Tech Stack:** FastAPI, SQLAlchemy, SQLite, React, TypeScript, Vite, Tailwind CSS, Pytest.

---

### Task 1: Initialize Backend Project and Dependencies

**Files:**
- Create: `backend/requirements.txt`
- Create: `backend/tests/test_setup.py`

**Step 1: Write the failing test**

```python
# backend/tests/test_setup.py
def test_requirements():
    try:
        import fastapi
        import sqlalchemy
        import pytest
        assert True
    except ImportError:
        assert False, "Dependencies not installed"
```

**Step 2: Run test to verify it fails**

Run: `pytest backend/tests/test_setup.py -v`
Expected: FAIL with "ImportError"

**Step 3: Write minimal implementation**

```text
# backend/requirements.txt
fastapi==0.104.1
uvicorn==0.24.0.post1
sqlalchemy==2.0.23
pytest==7.4.3
httpx==0.25.2
pydantic==2.5.2
```

Run: `pip install -r backend/requirements.txt`

**Step 4: Run test to verify it passes**

Run: `pytest backend/tests/test_setup.py -v`
Expected: PASS

**Step 5: Commit**

```bash
git add backend/requirements.txt backend/tests/test_setup.py
git commit -m "build: initialize backend dependencies"
```

---

### Task 2: Implement Database Models (Customer, Transaction, Alert)

**Files:**
- Create: `backend/database.py`
- Create: `backend/models.py`
- Create: `backend/tests/test_models.py`

**Step 1: Write the failing test**

```python
# backend/tests/test_models.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.database import Base
from backend.models import Customer, Transaction, Alert

def test_create_customer_and_transaction():
    engine = create_engine('sqlite:///:memory:')
    Base.metadata.create_all(bind=engine)
    Session = sessionmaker(bind=engine)
    session = Session()

    customer = Customer(id="C1", name="John Doe", risk_score="High")
    session.add(customer)
    session.commit()

    tx = Transaction(id="T1", customer_id="C1", amount=1500000, type="cash_deposit")
    alert = Alert(id="A1", transaction_id="T1", rule_code="TM1.1", status="Pending")
    session.add(tx)
    session.add(alert)
    session.commit()

    assert session.query(Customer).count() == 1
    assert session.query(Transaction).count() == 1
    assert session.query(Alert).count() == 1
```

**Step 2: Run test to verify it fails**

Run: `pytest backend/tests/test_models.py -v`
Expected: FAIL with "ModuleNotFoundError" or "ImportError"

**Step 3: Write minimal implementation**

```python
# backend/database.py
from sqlalchemy.orm import declarative_base

Base = declarative_base()

# backend/models.py
from sqlalchemy import Column, String, Integer, Float, ForeignKey
from backend.database import Base

class Customer(Base):
    __tablename__ = "customers"
    id = Column(String, primary_key=True, index=True)
    name = Column(String)
    risk_score = Column(String)

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(String, primary_key=True, index=True)
    customer_id = Column(String, ForeignKey("customers.id"))
    amount = Column(Float)
    type = Column(String)

class Alert(Base):
    __tablename__ = "alerts"
    id = Column(String, primary_key=True, index=True)
    transaction_id = Column(String, ForeignKey("transactions.id"))
    rule_code = Column(String)
    status = Column(String)
```

**Step 4: Run test to verify it passes**

Run: `pytest backend/tests/test_models.py -v`
Expected: PASS

**Step 5: Commit**

```bash
git add backend/database.py backend/models.py backend/tests/test_models.py
git commit -m "feat: implement database models for str detection"
```

---

### Task 3: Implement Mock Data Generator for Fraud Scenarios

**Files:**
- Create: `backend/mock_data.py`
- Create: `backend/tests/test_mock_data.py`

**Step 1: Write the failing test**

```python
# backend/tests/test_mock_data.py
from backend.mock_data import generate_mock_data
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.database import Base
from backend.models import Customer, Transaction, Alert

def test_generate_mock_data():
    engine = create_engine('sqlite:///:memory:')
    Base.metadata.create_all(bind=engine)
    Session = sessionmaker(bind=engine)
    session = Session()

    generate_mock_data(session)
    
    # Verify TM1.1 scenario (High value cash deposit)
    tm_alert = session.query(Alert).filter_by(rule_code="TM1.1").first()
    assert tm_alert is not None
    assert tm_alert.status == "Pending"
    
    # Verify TY1.1 scenario (Structuring below 10 lakh)
    ty_alert = session.query(Alert).filter_by(rule_code="TY1.1").first()
    assert ty_alert is not None
```

**Step 2: Run test to verify it fails**

Run: `pytest backend/tests/test_mock_data.py -v`
Expected: FAIL due to missing `generate_mock_data` function.

**Step 3: Write minimal implementation**

```python
# backend/mock_data.py
import uuid
from backend.models import Customer, Transaction, Alert

def generate_mock_data(session):
    # Scenario 1: TM1.1 High value cash deposit (> 10,00,000)
    c1 = Customer(id=str(uuid.uuid4()), name="Suspicious LLC", risk_score="High")
    t1 = Transaction(id=str(uuid.uuid4()), customer_id=c1.id, amount=1500000, type="cash_deposit")
    a1 = Alert(id=str(uuid.uuid4()), transaction_id=t1.id, rule_code="TM1.1", status="Pending")

    # Scenario 2: TY1.1 Structuring (just below 10 lakh)
    c2 = Customer(id=str(uuid.uuid4()), name="Jane Structurer", risk_score="Medium")
    t2 = Transaction(id=str(uuid.uuid4()), customer_id=c2.id, amount=999000, type="cash_deposit")
    a2 = Alert(id=str(uuid.uuid4()), transaction_id=t2.id, rule_code="TY1.1", status="Pending")
    
    session.add_all([c1, t1, a1, c2, t2, a2])
    session.commit()
```

**Step 4: Run test to verify it passes**

Run: `pytest backend/tests/test_mock_data.py -v`
Expected: PASS

**Step 5: Commit**

```bash
git add backend/mock_data.py backend/tests/test_mock_data.py
git commit -m "feat: generate mock data for fraud rules TM1.1 and TY1.1"
```

---

### Task 4: Implement FastAPI Endpoints for Alerts

**Files:**
- Create: `backend/main.py`
- Modify: `backend/tests/test_api.py` (Create)

**Step 1: Write the failing test**

```python
# backend/tests/test_api.py
from fastapi.testclient import TestClient
from backend.main import app
from backend.database import Base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.main import get_db

client = TestClient(app)

engine = create_engine('sqlite:///:memory:', connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

def test_get_alerts():
    response = client.get("/api/alerts")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
```

**Step 2: Run test to verify it fails**

Run: `pytest backend/tests/test_api.py -v`
Expected: FAIL missing `app` or routes.

**Step 3: Write minimal implementation**

```python
# backend/main.py
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.database import Base
from backend.models import Alert

app = FastAPI()

engine = create_engine("sqlite:///./str_demo.db", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/api/alerts")
def get_alerts(db: Session = Depends(get_db)):
    alerts = db.query(Alert).all()
    return alerts
```

**Step 4: Run test to verify it passes**

Run: `pytest backend/tests/test_api.py -v`
Expected: PASS

**Step 5: Commit**

```bash
git add backend/main.py backend/tests/test_api.py
git commit -m "feat: add api endpoint to fetch alerts"
```

---

### Task 5: Initialize Frontend React Application

**Files:**
- Run: `npm create vite@latest frontend -- --template react-ts`
- Modify: `frontend/package.json`

**Step 1: Write the failing test**

*(No explicit test here, build script will serve as verification)*

**Step 2: Run initialization**

Run: 
```bash
npm create vite@latest frontend -- --template react-ts
cd frontend
npm install
npm install tailwindcss postcss autoprefixer axios
npx tailwindcss init -p
```
Expected: Frontend scaffolding created.

**Step 3: Write minimal implementation**

Modify `frontend/tailwind.config.js`:
```javascript
/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
```

Modify `frontend/src/index.css`:
```css
@tailwind base;
@tailwind components;
@tailwind utilities;
```

**Step 4: Verify**

Run: `cd frontend && npm run build`
Expected: Build passes with no errors.

**Step 5: Commit**

```bash
git add frontend/
git commit -m "build: initialize react frontend with tailwind"
```

---

### Task 6: Implement Frontend Dashboard for Alerts

**Files:**
- Modify: `frontend/src/App.tsx`
- Create: `frontend/src/AlertDashboard.tsx`

**Step 1: Write minimal implementation**

```tsx
// frontend/src/AlertDashboard.tsx
import { useEffect, useState } from 'react';
import axios from 'axios';

interface Alert {
    id: string;
    transaction_id: string;
    rule_code: string;
    status: string;
}

export default function AlertDashboard() {
    const [alerts, setAlerts] = useState<Alert[]>([]);

    useEffect(() => {
        axios.get('http://localhost:8000/api/alerts')
             .then(res => setAlerts(res.data))
             .catch(err => console.error(err));
    }, []);

    return (
        <div className="p-8">
            <h1 className="text-2xl font-bold mb-4">STR Alert Dashboard</h1>
            <div className="bg-white shadow rounded-lg p-4">
                <table className="min-w-full">
                    <thead>
                        <tr>
                            <th className="px-4 py-2">Alert ID</th>
                            <th className="px-4 py-2">Transaction ID</th>
                            <th className="px-4 py-2">Rule Code</th>
                            <th className="px-4 py-2">Status</th>
                        </tr>
                    </thead>
                    <tbody>
                        {alerts.map(alert => (
                            <tr key={alert.id} className="border-t">
                                <td className="px-4 py-2">{alert.id}</td>
                                <td className="px-4 py-2">{alert.transaction_id}</td>
                                <td className="px-4 py-2 font-semibold text-red-600">{alert.rule_code}</td>
                                <td className="px-4 py-2">{alert.status}</td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
}
```

```tsx
// frontend/src/App.tsx
import AlertDashboard from './AlertDashboard';

function App() {
  return (
    <div className="bg-gray-100 min-h-screen">
      <AlertDashboard />
    </div>
  )
}

export default App;
```

**Step 2: Verify it passes (build test)**

Run: `cd frontend && npm run build`
Expected: Build passes.

**Step 3: Commit**

```bash
git add frontend/src/App.tsx frontend/src/AlertDashboard.tsx
git commit -m "feat: add frontend dashboard to view alerts"
```

---

### Task 7: Wire up CORS and Demo Script

**Files:**
- Modify: `backend/main.py`
- Create: `run_demo.sh`

**Step 1: Write minimal implementation**

```python
# backend/main.py (Add CORS and auto-seed data)
from fastapi.middleware.cors import CORSMiddleware
from backend.mock_data import generate_mock_data

# ... existing code ...
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup_event():
    # Seed mock data on startup if empty
    db = SessionLocal()
    from backend.models import Alert
    if db.query(Alert).count() == 0:
        generate_mock_data(db)
    db.close()
```

```bash
#!/bin/bash
# run_demo.sh
echo "Starting STR Demo App..."
cd backend
uvicorn main:app --reload --port 8000 &
BACKEND_PID=$!
cd ../frontend
npm run dev -- --port 3000 &
FRONTEND_PID=$!
echo "Demo running at http://localhost:3000"
wait
```

Run: `chmod +x run_demo.sh`

**Step 2: Commit**

```bash
git add backend/main.py run_demo.sh
git commit -m "feat: setup cors and demo startup script with auto mock generation"
```