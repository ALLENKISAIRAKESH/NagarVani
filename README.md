# NagarVani (నగరవాణి · नगरवाणी)
### Voice-First Municipal Grievance & Civic Services Infrastructure for Bharat

> **Scaler × Wispr Flow Hackathon 2026 — Round 2 Build**  
> **Team:** Combate  
> **Members:** Allenki Sai Rakesh & Mitta Aryan Rupesh (MLRITM, Hyderabad, Telangana)  
> **Theme:** Public Infrastructure and Civic Services  
> **Live Demo & Docker Port:** `http://localhost:8000`

---

## 1. Executive Summary & The Problem
Over **700 million citizens across Bharat** face severe digital and linguistic exclusion when dealing with urban civic governance. Today, reporting a broken streetlight, an open drainage hazard, a contaminated water pipe, or a dangerous road pothole forces citizens through complex, 15-field English municipal portals (e.g. GHMC, BBMP, Swachhata apps) plagued by multi-step dropdowns, OTPs, and captchas. As a result, **under 5% of civic grievances are ever registered**, while municipal ward officers operate blindly without real-time localized situational awareness.

**NagarVani** (*Nagar* = City/Municipality, *Vani* = Voice) completely removes typing, English forms, and friction:
- **Citizens simply speak in their mother tongue** (Telugu, Hindi, Hinglish, or English).
- The **voice-first pipeline** parses audio streams, automatically extracts the municipal department, specific defect type, landmark/ward, and severity level.
- Automatically clusters duplicate reports in the same geographical ward to prevent duplicate work orders.
- Generates an official SLA-bound municipal ticket (e.g. `NV-1002`) and **speaks natural audio confirmation back to the citizen** in their native dialect.
- Citizens can **query ticket status by voice** anytime: *"Mera ticket NV-1001 ka status kya hai?"* and receive a spoken progress update.
- Ward officers receive a real-time triage console with SLA countdown clocks, verified resolution workflows, and municipal analytics.

---

## 2. Core Voice-First Flow (End-to-End)
```
[ Citizen Speaks ] ──> [ Audio Stream / VAD ]
                              │
                              ▼
               [ Wispr Flow / Web Speech API ]
                              │ (Multilingual Vernacular ASR)
                              ▼
           [ Vernacular NLP & Entity Extractor ]
             ├── Language Detect: Telugu / Hindi / Hinglish / English
             ├── Dept Classifier: Sanitation / Electrical / Roads / Water / Health
             ├── Landmark Extraction: Regex + Geo-Ontology (e.g., KPHB Phase 3, Miyapur)
             └── Severity Triage: Critical (12h SLA) / High (24h) / Medium (48h)
                              │
                              ▼
              [ Spatial Duplicate Clustering ]
             ├── Proximity match within 200m & 48h
             └── Upvotes existing ticket if duplicate
                              │
                              ▼
              [ SQLite / PostGIS Civic Store ]
                              │
             ┌────────────────┴────────────────┐
             ▼                                 ▼
[ Vernacular TTS Feedback ]         [ Municipal Ward Console ]
- Spoken confirmation in native      - Real-time grievance triage
  tongue via Web Speech API          - SLA countdown clocks
- Spoken status tracker              - One-click resolution
```

---

## 3. Zero-Secret-Key Guarantee
The build starts and runs **100% out of the box with zero secret keys required**:
- If `GEMINI_API_KEY` or `WISPR_API_KEY` are not set, the platform uses its high-accuracy deterministic phonetic-semantic entity extractor and Web Speech API.
- Judges can clone and boot the container immediately without editing `.env` or configuring external API accounts.

---

## 4. One-Command Quickstart (Docker Compose)

### Using Docker Compose:
```bash
# Clone the repository
git clone https://github.com/ALLENKISAIRAKESH/NagarVani.git
cd NagarVani

# Start with ONE command:
docker compose up --build
```
Open **[http://localhost:8000](http://localhost:8000)** in your browser!

### Running Locally without Docker (Python 3.11):
```bash
pip install -r requirements.txt
uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload
```

---

## 5. Automated Tests
Run the test suite with:
```bash
pytest backend/tests/test_voice_flow.py -v
```
All 9 unit and integration tests verify:
- Health check & zero-key status
- Multilingual language detection (Telugu, Hindi, English)
- End-to-end voice grievance registration & department routing
- Voice status inquiry & spoken response generator
- Municipal ticket lifecycle & status transitions
- Ward operational analytics calculations
- Light-theme UI serving & duplicate proximity clustering

---

## 6. API Reference

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/health` | Healthcheck and zero-key provider status |
| `POST` | `/api/voice/report` | Main voice intake: parses speech, extracts entities, registers ticket, returns spoken audio text |
| `POST` | `/api/voice/query` | Spoken status lookup: parses ticket number and generates vernacular audio update |
| `GET` | `/api/tickets` | Query municipal tickets with department/status filters |
| `GET` | `/api/tickets/{id}` | Get ticket details |
| `PATCH` | `/api/tickets/{id}` | Ward officer status updates (Reported → Assigned → In Progress → Resolved) |
| `POST` | `/api/tickets/{id}/upvote`| Citizen upvote on duplicate civic issue |
| `GET` | `/api/analytics` | Real-time municipal KPIs, SLA velocity, and language distribution |

---

## 7. Submission Checklist Verification
- [x] **Public GitHub Repo** with one-command `docker compose up` setup.
- [x] **Zero Secret Keys Needed**: App runs immediately on boot without requiring external credentials.
- [x] **Voice-First Prototype**: Primary user interaction is 100% voice speaking and listening.
- [x] **Pitch Deck PDF**: Detailed under-10MB PDF covering problem, market, dependencies, and launch plan.
- [x] **YouTube Demo Script**: 3-minute video walkthrough guide.
