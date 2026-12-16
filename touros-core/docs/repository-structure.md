# TOUROS AI TEAM — Repository Structure

```text
touros-ai-team/
├── apps/
│   ├── api/
│   │   ├── app/
│   │   │   ├── main.py
│   │   │   ├── config.py
│   │   │   ├── schemas.py
│   │   │   ├── registry.py
│   │   │   ├── auth.py
│   │   │   └── db.py
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   └── web/                         # Command Center — Phase 2 placeholder
├── agents/
│   ├── orchestrator/                # Sophia; Archon is human CEO
│   ├── marketing/                   # Logos + Ereuna, Nibras, Eikona,
│   │                                # Zayyan, Siraj, Nami, Bayan
│   ├── sales/                       # Proodos
│   ├── customer_experience/         # Rifq
│   ├── operations/                  # Tibyan
│   ├── finance/                     # Mizan
│   └── intelligence/                # Genosis
├── database/
│   ├── migrations/
│   └── seeds/
├── contracts/
│   └── openapi.yaml
├── docs/
├── workers/                         # Phase 2 placeholder
├── integrations/                    # Phase 3+ placeholder
├── tests/
├── .env.example
├── docker-compose.yml
└── README.md
```

The repository preserves the existing API, database migrations, contracts and
approved roster/KPI/SOP documentation. Agent folders contain approved role
metadata and are not independent autonomous services yet.
