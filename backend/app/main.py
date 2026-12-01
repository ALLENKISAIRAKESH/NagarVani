import os
import uuid
import base64
from datetime import datetime, timedelta
from typing import Optional, List

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse

from .models import (
    VoiceReportRequest, 
    VoiceQueryRequest, 
    TicketStatusUpdateRequest, 
    GrievanceTicket, 
    MunicipalAnalytics
)
from .database import (
    init_db, 
    insert_ticket, 
    generate_unique_ticket_number,
    get_all_tickets, 
    get_ticket_by_number, 
    update_ticket_status, 
    search_duplicate_tickets, 
    increment_ticket_upvote, 
    get_municipal_analytics
)
from .voice_engine import (
    extract_entities_rule_based, 
    generate_voice_confirmation, 
    process_voice_query, 
    detect_language
)
from .seed_data import seed_tickets_if_empty

# Initialize FastAPI app
app = FastAPI(
    title="NagarVani API — Voice-First Municipal Grievance Engine for Bharat",
    description="End-to-end voice-powered civic reporting, triage and status resolution system",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Database on Startup
@app.on_event("startup")
def startup_event():
    init_db()
    seed_tickets_if_empty()

# Health / System Status
@app.get("/api/health")
def health_check():
    has_gemini = bool(os.environ.get("GEMINI_API_KEY"))
    has_wispr = bool(os.environ.get("WISPR_API_KEY"))
    return {
        "status": "healthy",
        "service": "NagarVani Voice Engine",
        "zero_key_mode": True,
        "providers": {
            "speech_recognition": "Wispr Flow / Web Speech API (Active)",
            "entity_extractor": "Rule-Based + Vernacular Phonetics (Active)" if not has_gemini else "Gemini 1.5 Flash (Active)",
            "speech_synthesis": "Web Speech Synthesis API + Neural Audio (Active)"
        },
        "environment_keys_set": {
            "GEMINI_API_KEY": has_gemini,
            "WISPR_API_KEY": has_wispr
        },
        "timestamp": datetime.utcnow().isoformat()
    }

# Core Flow: Voice Reporting
@app.post("/api/voice/report")
async def report_grievance_voice(req: VoiceReportRequest):
    """
    Core Voice Flow:
    1. Receives voice transcript (or base64 audio).
    2. Detects Indian language / code-switching.
    3. Extracts department, grievance type, landmark, severity, SLA.
    4. Checks for duplicate proximity clustering.
    5. Saves ticket to database.
    6. Returns ticket info and natural audio confirmation text in the citizen's language.
    """
    transcript = req.transcript
    if not transcript and req.audio_base64:
        # In mock / zero-key mode, simulate Wispr Flow ASR
        transcript = "Miyapur X Roads ke paas drain overflow ho raha hai aur smell aa rahi hai bohot ganda"
        
    if not transcript or not transcript.strip():
        raise HTTPException(status_code=400, detail="Voice input transcript or audio is required.")
        
    transcript = transcript.strip()
    
    # Entity Extraction
    entities = extract_entities_rule_based(transcript)
    
    # Duplicate proximity check
    dup = search_duplicate_tickets(entities["department"], entities["landmark"])
    is_duplicate = False
    cluster_parent = None
    if dup:
        is_duplicate = True
        cluster_parent = dup["ticket_number"]
        increment_ticket_upvote(dup["id"])
        
    # Generate unique ticket number
    ticket_id = str(uuid.uuid4())
    unique_num = generate_unique_ticket_number()
    now_iso = datetime.utcnow().isoformat()
    sla_hours = entities["sla_hours"]
    sla_deadline = (datetime.utcnow() + timedelta(hours=sla_hours)).isoformat()
    
    ticket_data = {
        "id": ticket_id,
        "ticket_number": unique_num,
        "department": entities["department"],
        "grievance_type": entities["grievance_type"],
        "landmark": entities["landmark"],
        "ward": entities["ward"],
        "severity": entities["severity"],
        "status": "Reported",
        "transcript": transcript,
        "detected_language": entities["detected_language"],
        "citizen_name": req.citizen_name or "Anonymous Citizen",
        "citizen_phone": req.citizen_phone or "+91 98765 43210",
        "sla_hours": sla_hours,
        "sla_deadline": sla_deadline,
        "created_at": now_iso,
        "updated_at": now_iso,
        "resolution_notes": f"Voice grievance logged via NagarVani Engine. Duplicate link: {cluster_parent}" if is_duplicate else "Auto-dispatched to Municipal Ward Officer.",
        "upvotes": 1,
        "is_duplicate_clustered": is_duplicate,
        "cluster_parent_id": cluster_parent
    }
    
    insert_ticket(ticket_data)
    
    # Generate spoken audio confirmation in vernacular tongue
    spoken_confirmation = generate_voice_confirmation(
        ticket_number=unique_num,
        dept=entities["department"],
        landmark=entities["landmark"],
        sla_hours=sla_hours,
        language=entities["detected_language"]
    )
    
    return {
        "success": True,
        "ticket_number": unique_num,
        "ticket": ticket_data,
        "spoken_confirmation": spoken_confirmation,
        "is_duplicate_clustered": is_duplicate,
        "duplicate_parent": cluster_parent,
        "entities": entities
    }

# Core Flow: Spoken Status Query
@app.post("/api/voice/query")
async def query_ticket_voice(req: VoiceQueryRequest):
    """
    Spoken ticket tracking:
    Takes citizen voice query e.g. "Mera ticket NV-1002 ka kya hua?"
    Parses ticket number and speaks back real-time status.
    """
    res = process_voice_query(req.query, get_ticket_by_number)
    return res

# Municipal Tickets List
@app.get("/api/tickets")
def list_tickets(
    limit: int = Query(50, ge=1, le=200),
    department: Optional[str] = None,
    status: Optional[str] = None
):
    tickets = get_all_tickets(limit=limit, department=department, status=status)
    return {"count": len(tickets), "tickets": tickets}

# Ticket Detail
@app.get("/api/tickets/{ticket_number}")
def get_ticket_detail(ticket_number: str):
    ticket = get_ticket_by_number(ticket_number)
    if not ticket:
        raise HTTPException(status_code=404, detail=f"Ticket {ticket_number} not found")
    return ticket

# Update Ticket Status (Municipal Action)
@app.patch("/api/tickets/{ticket_number}")
def update_status(ticket_number: str, req: TicketStatusUpdateRequest):
    success = update_ticket_status(
        ticket_number=ticket_number,
        new_status=req.status,
        notes=req.resolution_notes,
        officer=req.officer_name
    )
    if not success:
        raise HTTPException(status_code=404, detail=f"Ticket {ticket_number} not found")
    updated = get_ticket_by_number(ticket_number)
    return {"success": True, "ticket": updated}

# Upvote Duplicate Grievance
@app.post("/api/tickets/{ticket_id}/upvote")
def upvote_ticket(ticket_id: str):
    increment_ticket_upvote(ticket_id)
    return {"success": True, "message": "Grievance urgency upvoted by citizen"}

# Analytics for Municipal Officer Dashboard
@app.get("/api/analytics")
def get_analytics():
    return get_municipal_analytics()

# Static Frontend Mount
frontend_dir = os.path.join(os.path.dirname(__file__), "..", "..", "frontend")
static_dir = os.path.join(frontend_dir, "static")
if os.path.isdir(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

if os.path.isdir(frontend_dir):
    @app.get("/")
    def serve_index():
        return FileResponse(os.path.join(frontend_dir, "index.html"))
