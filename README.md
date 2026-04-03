# TicketAI — Support Ticket Analyzer

A full-stack app that classifies support tickets using **local NLP heuristics** — no external AI APIs.

---

## 1. How to Run the Project

### Option A: Docker

```bash
git clone <https://github.com/chiragdhanerwal/AI-Powered-Support-Ticket-Triage.git>
cd SupportIQ
docker-compose up --build
```

| Service  | URL                        |
|----------|---------------------------|
| Frontend | http://localhost:3000      |
| Backend  | http://localhost:8000      |
| API Docs | http://localhost:8000/docs |

---

### Option B: Run Locally (Without Docker)

**Backend**
```bash
cd backend
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
# Runs at http://localhost:8000
```

**Frontend**
```bash
cd frontend
npm install
npm run dev
# Runs at http://localhost:5173
```

**Tests**
```bash
cd backend
source venv/bin/activate
pytest tests/ -v
# Expected: 25 passed
```
---

## 2. Architecture Explanation

```
hackathon/
├── docker-compose.yml
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app, CORS, router registration
│   │   ├── database.py          # SQLAlchemy SQLite engine + session
│   │   ├── models.py            # Ticket ORM model
│   │   ├── schemas.py           # Pydantic request/response + validation
│   │   ├── routers/
│   │   │   └── tickets.py       # Controller: POST /analyze, GET /tickets
│   │   ├── services/
│   │   │   └── ticket_service.py# Orchestrates analysis + DB persistence
│   │   └── analyzer/
│   │       ├── rules.json       # ⭐ All keyword rules live here (config-driven)
│   │       ├── classifier.py    # Category: Billing/Technical/Account/Feature/Security
│   │       ├── urgency.py       # Detects urgency keywords
│   │       ├── priority.py      # Assigns P0–P3 priority
│   │       ├── keywords.py      # Extracts + deduplicates matched keywords
│   │       ├── confidence.py    # Scores 0.0–1.0 confidence
│   │       └── engine.py        # Runs the full pipeline
│   └── tests/
│       └── test_analyzer.py     # 25 unit tests
└── frontend/
    └── src/
        ├── App.jsx              # Root layout (analyze form + history table)
        ├── api/tickets.js       # fetch() wrappers for the REST API
        └── components/
            ├── TicketForm.jsx   # Textarea + submit + loading/error states
            ├── ResultPanel.jsx  # Shows category, priority, urgency, confidence
            └── TicketTable.jsx  # Ticket history (latest first)
```

### API Endpoints

| Method | Endpoint           | Description                       |
|--------|--------------------|-----------------------------------|
| POST   | `/tickets/analyze` | Analyze + persist ticket           |
| GET    | `/tickets`         | Return latest tickets (max 200)   |
| GET    | `/health`          | Health check                      |

### NLP Pipeline (per ticket)

```
message → classify() → detect_urgency() → assign_priority() → extract_keywords() → confidence() → AnalysisResult
```

---

## 3. Design Decisions

| Decision | Rationale |
|---|---|
| **FastAPI** | Auto-generates OpenAPI docs, native Pydantic integration, minimal boilerplate |
| **SQLite** | Zero-config for local/Docker deployment; swappable to Postgres with a 2-line change in `database.py` |
| **Config-driven `rules.json`** | Keyword rules are completely separated from logic — a non-engineer can tune classification without touching Python |
| **5-module analyzer** | Each stage (classify, urgency, priority, keywords, confidence) is independently testable and replaceable |
| **Relative imports in `app/`** | Standard Python package structure; modules communicate internally via imports, not subprocesses |
| **Optimistic UI update** | New ticket appears in the history table instantly (without a server round-trip) for a snappy UX |

---

## 4. Limitations

| Limitation | Impact |
|---|---|
| **Nolemmatization** | `"billed"` won't match `"billing"` unless explicitly listed |
| **No negation handling** | `"not urgent"` is still flagged as urgent |
| **Single-label classification** | A ticket about a billing security breach gets only one category |
| **Linear confidence scoring** | Doesn't capture ambiguity well; an ML model would be more accurate |
| **Security rule can false-positive** | `"feature request about security settings"` → incorrectly escalated to P0 |
| **SQLite single-writer** | Not suitable for concurrent multi-instance deployments |

---

## 5. Custom Rule — Security Escalation

### What It Does

Any ticket containing security-related terms is **automatically escalated to category `Security` and priority `P0`**, regardless of any other signals in the message.

**Trigger keywords include:** `hack`, `hacked`, `breach`, `compromised`, `unauthorized`, `vulnerability`, `exploit`, `leak`, `phishing`, `ransomware`, `stolen`, `ddos`, `intrusion`, `brute force`, `account takeover`

### Example

> *"Our database was hacked and user credentials were leaked, please help ASAP"*

```json
{
  "category": "Security",
  "priority": "P0",
  "is_urgent": true,
  "confidence": 0.91
}
```

### Why This Rule Exists

Security incidents have an **asymmetric risk profile**:
- A **missed breach** left at P2 → catastrophic data loss, legal liability, user trust destroyed
- A **false-positive P0** → one unnecessary human review (low cost)

The expected cost of under-reacting is far greater than over-reacting. Forcing P0 + a distinct `Security` category ensures the ticket **immediately surfaces to on-call security personnel** and bypasses the normal triage queue — reducing Mean Time to Detection (MTTD).

The rule is implemented in two places:
- `classifier.py` — Security keywords match at 2× weight and **override all other categories**
- `priority.py` — Security category returns P0 with signal `"security-escalation"` before checking any other signals
