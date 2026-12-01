import uuid
from datetime import datetime, timedelta
from .database import get_db_connection, insert_ticket

INITIAL_TICKETS = [
    {
        "id": str(uuid.uuid4()),
        "ticket_number": "NV-1001",
        "department": "Electrical & Street Lighting",
        "grievance_type": "Non-Functional Streetlight / Public Darkness",
        "landmark": "Kukatpally KPHB Phase 3",
        "ward": "Ward 108 - Kukatpally",
        "severity": "High",
        "status": "In Progress",
        "transcript": "Kukatpally KPHB Phase 3 lo main road meeda streetlight rendu rojula nunchi velagadam ledu, raatrelu chala cheekatiga undi, accident ayye chance undi.",
        "detected_language": "Telugu",
        "citizen_name": "Ramesh Varma",
        "citizen_phone": "+91 98480 11223",
        "sla_hours": 24,
        "sla_deadline": (datetime.utcnow() + timedelta(hours=18)).isoformat(),
        "created_at": (datetime.utcnow() - timedelta(hours=6)).isoformat(),
        "updated_at": (datetime.utcnow() - timedelta(hours=2)).isoformat(),
        "resolution_notes": "[Officer K. Venkat Rao]: Lineman S. Murthy dispatched with hydraulic ladder truck.",
        "upvotes": 4,
        "is_duplicate_clustered": False
    },
    {
        "id": str(uuid.uuid4()),
        "ticket_number": "NV-1002",
        "department": "Sanitation & Solid Waste Management",
        "grievance_type": "Clogged / Overflowing Open Drainage Channel",
        "landmark": "Miyapur X Roads",
        "ward": "Ward 104 - Miyapur",
        "severity": "Critical",
        "status": "Reported",
        "transcript": "Miyapur X Roads ke paas drain overflow ho raha hai aur smell aa rahi hai bohot ganda, sadak par ganda paani beh raha hai, bimari failne ka khatra hai.",
        "detected_language": "Hindi",
        "citizen_name": "Mohammad Irfan",
        "citizen_phone": "+91 90001 44556",
        "sla_hours": 12,
        "sla_deadline": (datetime.utcnow() + timedelta(hours=8)).isoformat(),
        "created_at": (datetime.utcnow() - timedelta(hours=4)).isoformat(),
        "updated_at": (datetime.utcnow() - timedelta(hours=4)).isoformat(),
        "resolution_notes": "Awaiting sanitation super-sucker de-silting crew assignment.",
        "upvotes": 7,
        "is_duplicate_clustered": False
    },
    {
        "id": str(uuid.uuid4()),
        "ticket_number": "NV-1003",
        "department": "Roads, Pavements & Bridges",
        "grievance_type": "Hazardous Road Pothole / Surface Damage",
        "landmark": "Hitech City Metro Pillar 42",
        "ward": "Ward 112 - Madhapur",
        "severity": "Critical",
        "status": "Assigned",
        "transcript": "Near Hitech City Metro Station Pillar 42, massive crater pothole on left lane. Two bike riders skid yesterday night. Immediate bitumen patch work needed.",
        "detected_language": "English",
        "citizen_name": "Priyanka Sen",
        "citizen_phone": "+91 97003 88990",
        "sla_hours": 12,
        "sla_deadline": (datetime.utcnow() + timedelta(hours=5)).isoformat(),
        "created_at": (datetime.utcnow() - timedelta(hours=7)).isoformat(),
        "updated_at": (datetime.utcnow() - timedelta(hours=1)).isoformat(),
        "resolution_notes": "[Er. M. Praveen Kumar]: Cold-mix bitumen repair team assigned with batch mix truck.",
        "upvotes": 12,
        "is_duplicate_clustered": False
    },
    {
        "id": str(uuid.uuid4()),
        "ticket_number": "NV-1004",
        "department": "Water Supply & Sewerage",
        "grievance_type": "Pipeline Leakage / Contaminated Water Supply",
        "landmark": "Near Gandhi Hospital Gate 2",
        "ward": "Ward 95 - Musheerabad",
        "severity": "High",
        "status": "In Progress",
        "transcript": "Gandhi Hospital Gate 2 daggara drinking water pipeline leak aiyyi lakshala litirla neellu road meedaki pothundi, water pressure chala low aipoyindi.",
        "detected_language": "Telugu",
        "citizen_name": "K. Srinivas",
        "citizen_phone": "+91 94411 77665",
        "sla_hours": 24,
        "sla_deadline": (datetime.utcnow() + timedelta(hours=14)).isoformat(),
        "created_at": (datetime.utcnow() - timedelta(hours=10)).isoformat(),
        "updated_at": (datetime.utcnow() - timedelta(hours=3)).isoformat(),
        "resolution_notes": "[Smt. L. Sunitha Devi]: Valve section isolated. Excavator team repairing joint weld.",
        "upvotes": 5,
        "is_duplicate_clustered": False
    },
    {
        "id": str(uuid.uuid4()),
        "ticket_number": "NV-1005",
        "department": "Public Health & Vector Control",
        "grievance_type": "Vector Pest Outbreak / Mosquito Stagnation",
        "landmark": "Dilsukhnagar Bus Depot",
        "ward": "Ward 82 - Malakpet",
        "severity": "Medium",
        "status": "Resolved",
        "transcript": "Dilsukhnagar bus depot back side stagnant rain water lo machar bohot jyada ho gaye hain, fogging machine bhej kar spray karwao.",
        "detected_language": "Hinglish",
        "citizen_name": "Sunil Gupta",
        "citizen_phone": "+91 91234 56789",
        "sla_hours": 48,
        "sla_deadline": (datetime.utcnow() - timedelta(hours=2)).isoformat(),
        "created_at": (datetime.utcnow() - timedelta(hours=30)).isoformat(),
        "updated_at": (datetime.utcnow() - timedelta(hours=2)).isoformat(),
        "resolution_notes": "[Dr. A. Srinivasulu]: Thermal fogging and larvicide spraying completed across 500m radius.",
        "upvotes": 3,
        "is_duplicate_clustered": False
    }
]

def seed_tickets_if_empty():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT 1 FROM tickets WHERE ticket_number = 'NV-1001';")
    exists = cursor.fetchone()
    conn.close()
    
    if not exists:
        for ticket in INITIAL_TICKETS:
            try:
                insert_ticket(ticket)
            except Exception:
                pass
        print(f"Pre-seeded sample municipal grievance tickets.")
