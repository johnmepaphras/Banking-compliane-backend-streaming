agentic-str-system/
│
├── README.md
├── requirements.txt
├── docker-compose.yml
├── .env.example
│
├── app/
│   ├── main.py
│   ├── config/
│   │   └── settings.py
│   │
│   ├── database/
│   │   ├── db.py
│   │   └── models.py
│   │
│   ├── orchestrator/
│   │   └── orchestrator.py
│   │
│   ├── agents/
│   │   ├── monitoring_agent.py
│   │   ├── behavioral_agent.py
│   │   ├── network_agent.py
│   │   ├── alert_agent.py
│   │   ├── investigator_agent.py
│   │   ├── str_agent.py
│   │   └── compliance_agent.py
│   │
│   ├── services/
│   │   ├── risk_fusion.py
│   │   ├── graph_service.py
│   │   └── transaction_service.py
│   │
│   ├── api/
│   │   ├── transactions.py
│   │   ├── alerts.py
│   │   └── str_reports.py
│   │
│   └── utils/
│       └── logger.py
│
└── tests/
    └── test_system.py
