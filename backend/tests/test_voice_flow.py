import pytest
from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.database import init_db
from backend.app.seed_data import seed_tickets_if_empty
from backend.app.voice_engine import extract_entities_rule_based, detect_language

@pytest.fixture(scope="module", autouse=True)
def setup_db():
    init_db()
    seed_tickets_if_empty()

client = TestClient(app)

def test_health_check():
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["zero_key_mode"] is True

def test_language_detection():
    assert detect_language("Kukatpally lo streetlight rendu rojula nunchi velagadam ledu") == "Telugu"
    assert detect_language("Miyapur ke paas drain overflow ho raha hai aur smell aa rahi hai") == "Hindi"
    assert detect_language("Pothole on left lane near metro station") == "English"

def test_voice_report_telugu():
    req = {
        "transcript": "Kukatpally KPHB Phase 3 lo main road meeda streetlight rendu rojula nunchi velagadam ledu, raatrelu chala cheekatiga undi",
        "citizen_name": "Suresh Babu",
        "citizen_phone": "+91 99887 76655"
    }
    response = client.post("/api/voice/report", json=req)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["ticket"]["department"] == "Electrical & Street Lighting"
    assert data["ticket"]["grievance_type"] == "Non-Functional Streetlight / Public Darkness"
    assert "Kukatpally" in data["ticket"]["landmark"] or "Kphb" in data["ticket"]["landmark"]
    assert "Telugu" in data["ticket"]["detected_language"]
    assert "Mee shikayatu darj cheyabadindi" in data["spoken_confirmation"]

def test_voice_report_hindi():
    req = {
        "transcript": "Miyapur X Roads ke paas drain overflow ho raha hai aur smell aa rahi hai bohot ganda sadak par paani",
        "citizen_name": "Ramesh Kumar"
    }
    response = client.post("/api/voice/report", json=req)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["ticket"]["department"] == "Sanitation & Solid Waste Management"
    assert data["ticket"]["grievance_type"] == "Clogged / Overflowing Open Drainage Channel"
    assert "Aapki shikayat" in data["spoken_confirmation"]

def test_voice_status_query():
    # First query existing seed ticket
    req = {"query": "Mera ticket NV-1001 ka status kya hai?"}
    response = client.post("/api/voice/query", json=req)
    assert response.status_code == 200
    data = response.json()
    assert data["found"] is True
    assert "NV-1001" in data["spoken_response"]

def test_municipal_ticket_lifecycle():
    # List tickets
    response = client.get("/api/tickets")
    assert response.status_code == 200
    tickets = response.json()["tickets"]
    assert len(tickets) > 0
    
    first_ticket_num = tickets[0]["ticket_number"]
    
    # Update status to Resolved
    patch_req = {
        "status": "Resolved",
        "resolution_notes": "Repairs verified with field inspection photo.",
        "officer_name": "Er. K. Venkat Rao"
    }
    patch_resp = client.patch(f"/api/tickets/{first_ticket_num}", json=patch_req)
    assert patch_resp.status_code == 200
    assert patch_resp.json()["ticket"]["status"] == "Resolved"

def test_municipal_analytics():
    response = client.get("/api/analytics")
    assert response.status_code == 200
    analytics = response.json()
    assert "total_tickets" in analytics
    assert "departments" in analytics
    assert len(analytics["departments"]) > 0

def test_frontend_light_theme_served():
    response = client.get("/")
    assert response.status_code == 200
    html = response.text
    assert "NagarVani" in html
    assert "bg-slate-50" in html
    assert "class=\"dark\"" not in html

def test_duplicate_proximity_clustering():
    # NV-1002 is seeded at Miyapur X Roads under Sanitation & Solid Waste Management
    req = {
        "transcript": "Miyapur X Roads ke paas drain overflow ho raha hai aur smell aa rahi hai",
        "citizen_name": "Neighbor Citizen"
    }
    response = client.post("/api/voice/report", json=req)
    assert response.status_code == 200
    data = response.json()
    assert data["is_duplicate_clustered"] is True
    assert data["duplicate_parent"] is not None
