import os
import re
import json
import uuid
from datetime import datetime, timedelta
from typing import Dict, Any, Tuple

# Department Mapping
DEPARTMENTS = {
    "Sanitation & Solid Waste Management": [
        "garbage", "kachra", "dustbin", "drain", "nali", "overflow", "smell", "rotting", 
        "dumpyat", "chetha", "sweeper", "waste", "cleaning", "trash", "gutter"
    ],
    "Electrical & Street Lighting": [
        "streetlight", "light", "bulb", "dark", "andhera", "wire", "pole", "transformer", 
        "spark", "sparking", "power cut", "current", "cheekati", "pole breakdown", "meter", "lamp"
    ],
    "Roads, Pavements & Bridges": [
        "pothole", "gadda", "road", "pavement", "footpath", "speedbreaker", "tar", 
        "broken road", "pit", "divider", "manhole", "open manhole", "dug", "pipeline pit", "rough"
    ],
    "Water Supply & Sewerage": [
        "water", "pani", "neellu", "drinking water", "supply", "pipeline leak", "leakage", 
        "low pressure", "contaminated", "dirty water", "muddy water", "tanker", "pipe burst"
    ],
    "Public Health & Vector Control": [
        "mosquito", "machar", "dengue", "malaria", "spray", "fogging", "stagnant water", 
        "flies", "clinic", "fever", "epidemic", "stray dogs", "dog bite"
    ],
    "Town Planning & Encroachments": [
        "encroachment", "illegal shop", "footpath blocked", "illegal construction", "kabza", 
        "illegal hoarding", "noise", "hawker"
    ]
}

# Severity rules
SEVERITY_TRIGGERS = {
    "Critical": [
        "accident", "open manhole", "sparking", "wire fall", "electric shock", "danger", 
        "emergency", "chala pramadam", "jaan ka khatra", "flood", "water entered house", "burst"
    ],
    "High": [
        "overflowing", "andhera", "cheekati", "dark", "no water", "3 days", "4 days", 
        "smell", "dengue", "mosquito swarm", "huge pothole", "bada gadda"
    ],
    "Medium": [
        "broken", "leak", "clean", "slow", "delay", "waste", "garbage"
    ]
}

# Known Telangana / Hyderabad Ward Landmarks for robust matching
LANDMARK_PATTERNS = [
    r"(pillar\s*(?:no\.?|number)?\s*\d+)",
    r"(kphb\s*(?:phase|colony)?\s*\d*)",
    r"(miyapur\s*(?:x\s*roads|cross\s*roads|metro)?)",
    r"(kukatpally\s*(?:y\s*junction|bazaar|main\s*road)?)",
    r"(hitech\s*city\s*(?:metro|cyber\s*towers|mindspace)?)",
    r"(gachibowli\s*(?:orbis|stadium|flyover)?)",
    r"(madhapur\s*(?:police\s*station|100\s*feet\s*road)?)",
    r"(ameerpet\s*(?:metro|cross\s*roads)?)",
    r"(secunderabad\s*(?:station|clock\s*tower)?)",
    r"(charminar\s*(?:bus\s*stand|market)?)",
    r"(lb\s*nagar\s*(?:ring\s*road|junction)?)",
    r"(dilsukhnagar\s*(?:bus\s*depot|main\s*road)?)",
    r"(kondapur\s*(?:rto|masjid\s*banda)?)",
    r"(jubilee\s*hills\s*(?:check\s*post|road\s*no\s*\d+)?)",
    r"(banjara\s*hills\s*(?:road\s*no\s*\d+)?)",
    r"(gandhi\s*hospital(?:\s*gate\s*\d*)?)",
    r"(near\s+[A-Za-z0-9\s]{3,30}(?:temple|masjid|church|hospital|school|college|station|gate|cross|circle|junction|flyover))"
]

def detect_language(text: str) -> str:
    """Detects whether citizen spoken text is Telugu, Hindi, Hinglish, or English."""
    telugu_keywords = ["lo", "meeda", "nunchi", "chetha", "neellu", "cheekati", "velagadam", "ledu", "chala", "undi", "babu", "ikkada", "cheyyandi", "choodandi", "rojula"]
    hindi_keywords = ["hai", "ke", "paas", "mein", "gadda", "kachra", "pani", "andhera", "bohot", "raat", "ho", "gaya", "band", "se", "karo", "jaldi", "khatra"]
    
    words = [w.lower() for w in re.findall(r'\b\w+\b', text)]
    telugu_hits = sum(1 for w in words if w in telugu_keywords)
    hindi_hits = sum(1 for w in words if w in hindi_keywords)
    
    # Check script
    has_devanagari = bool(re.search(r'[\u0900-\u097F]', text))
    has_telugu = bool(re.search(r'[\u0C00-\u0C7F]', text))
    
    if has_telugu or telugu_hits >= 2:
        return "Telugu"
    elif has_devanagari or hindi_hits >= 2:
        return "Hindi"
    elif hindi_hits == 1 or any(k in words for k in ["bhai", "yaar", "sir", "babu"]):
        return "Hinglish"
    return "English"

def extract_entities_rule_based(transcript: str) -> Dict[str, Any]:
    """Offline deterministic entity extraction for Indian civic grievances."""
    text_lower = transcript.lower()
    
    # 1. Identify Department
    best_dept = "Public Infrastructure & Civic Services"
    max_dept_hits = 0
    for dept, kw_list in DEPARTMENTS.items():
        hits = sum(1 for kw in kw_list if kw in text_lower)
        if hits > max_dept_hits:
            max_dept_hits = hits
            best_dept = dept
            
    if max_dept_hits == 0:
        best_dept = "Sanitation & Solid Waste Management"  # default civic baseline
        
    # 2. Identify Severity
    severity = "Medium"
    for sev, triggers in SEVERITY_TRIGGERS.items():
        if any(trig in text_lower for trig in triggers):
            severity = sev
            break
            
    # SLA based on severity
    sla_map = {"Critical": 12, "High": 24, "Medium": 48, "Low": 72}
    sla_hours = sla_map.get(severity, 24)
    
    # 3. Extract Landmark / Location
    landmark = "Hyderabad Municipal Zone"
    for pattern in LANDMARK_PATTERNS:
        match = re.search(pattern, text_lower, re.IGNORECASE)
        if match:
            raw_match = match.group(1).strip()
            landmark = " ".join([w.capitalize() for w in raw_match.split()])
            break
            
    if landmark == "Hyderabad Municipal Zone":
        # Fallback to looking for "near / at / opposite / behind"
        loc_match = re.search(r"(?:near|at|opposite|behind|beside)\s+([a-zA-Z0-9\s]{3,25})", text_lower)
        if loc_match:
            landmark = "Near " + loc_match.group(1).strip().title()
            
    # 4. Synthesize Grievance Type (check specific hazard keywords before generic road/surface)
    grievance_type = "Civic Infrastructure Defect"
    if "manhole" in text_lower:
        grievance_type = "Uncovered / Damaged Open Manhole"
    elif "spark" in text_lower or "wire" in text_lower or "transformer" in text_lower:
        grievance_type = "Exposed Live Wire / Transformer Spark Hazard"
    elif "streetlight" in text_lower or "dark" in text_lower or "andhera" in text_lower or "cheekati" in text_lower or "velagadam" in text_lower or "light" in text_lower:
        grievance_type = "Non-Functional Streetlight / Public Darkness"
    elif "drain" in text_lower or "nali" in text_lower or "overflow" in text_lower:
        grievance_type = "Clogged / Overflowing Open Drainage Channel"
    elif "garbage" in text_lower or "kachra" in text_lower or "chetha" in text_lower or "waste" in text_lower:
        grievance_type = "Unattended Solid Waste / Garbage Accumulation"
    elif "water" in text_lower or "pipeline" in text_lower or "pani" in text_lower or "neellu" in text_lower:
        grievance_type = "Pipeline Leakage / Contaminated Water Supply"
    elif "mosquito" in text_lower or "machar" in text_lower:
        grievance_type = "Vector Pest Outbreak / Mosquito Stagnation"
    elif "pothole" in text_lower or "gadda" in text_lower or "crater" in text_lower or "broken road" in text_lower:
        grievance_type = "Hazardous Road Pothole / Surface Damage"
        
    detected_lang = detect_language(transcript)
    
    return {
        "department": best_dept,
        "grievance_type": grievance_type,
        "landmark": landmark,
        "ward": "Ward 108 - Kukatpally / GHMC",
        "severity": severity,
        "sla_hours": sla_hours,
        "detected_language": detected_lang
    }

def generate_voice_confirmation(ticket_number: str, dept: str, landmark: str, sla_hours: int, language: str) -> str:
    """Generates a natural audio confirmation message for the citizen in their preferred language."""
    if language == "Telugu":
        return f"Mee shikayatu darj cheyabadindi. Ticket number: {ticket_number}. Department: {dept}. {landmark} prantham lo {sla_hours} gantallo pariskaristamu. Dhanyavaadamu."
    elif language == "Hindi":
        return f"Aapki shikayat safalta-poorvak darj kar li gayi hai. Ticket number: {ticket_number}. Vibhaag: {dept}. {landmark} par {sla_hours} ghante mein action liya jayega. Dhanyavaad."
    elif language == "Hinglish":
        return f"Aapka complaint record ho gaya hai. Ticket number hai {ticket_number}. Department: {dept}. {landmark} location ke liye SLA deadline {sla_hours} hours hai. Thank you."
    else:
        return f"Your grievance has been officially registered. Ticket ID: {ticket_number}. Assigned to {dept}. Expected resolution at {landmark} within {sla_hours} hours. Thank you."

def process_voice_query(query: str, db_get_ticket_func) -> Dict[str, Any]:
    """Processes spoken status inquiries like 'Ticket NV-1002 ka status batao'."""
    text_lower = query.lower()
    lang = detect_language(query)
    
    # Extract ticket number
    match = re.search(r"(?:nv|ticket|no|number)?\s*[-#]?\s*(\d{4,5})", text_lower)
    if not match:
        match_full = re.search(r"nv-\d+", text_lower)
        target_num = match_full.group(0).upper() if match_full else None
    else:
        target_num = f"NV-{match.group(1)}"
        
    if not target_num:
        msg = "Ticket number spasht ga ledu. Dayachesi ticket number cheppandi (e.g. NV-1001)." if lang == "Telugu" else \
              "Kripya apna 4-digit ticket number bolein, jaise NV-1001." if lang in ["Hindi", "Hinglish"] else \
              "Could not identify ticket number. Please state your Ticket ID (e.g. NV-1001)."
        return {
            "found": False,
            "spoken_response": msg,
            "ticket": None
        }
        
    ticket = db_get_ticket_func(target_num)
    if not ticket:
        msg = f"Ticket {target_num} record lo kanapadaledu. Dayachesi sari chusukondi." if lang == "Telugu" else \
              f"Ticket {target_num} records mein nahi mila. Kripya check karein." if lang in ["Hindi", "Hinglish"] else \
              f"Ticket {target_num} was not found in our municipal database."
        return {
            "found": False,
            "spoken_response": msg,
            "ticket": None
        }
        
    status = ticket["status"]
    dept = ticket["department"]
    landmark = ticket["landmark"]
    sla = ticket["sla_hours"]
    
    if lang == "Telugu":
        spoken = f"Mee ticket {target_num} prastutam {status} lo undi. {dept} vibhagam {landmark} daggara pani chestundi. SLA deadline: {sla} gantalu."
    elif lang in ["Hindi", "Hinglish"]:
        spoken = f"Aapka ticket {target_num} abhi {status} status par hai. {dept} team {landmark} par karyavahi kar rahi hai. SLA: {sla} ghante."
    else:
        spoken = f"Status update for Ticket {target_num}: Currently {status}. Managed by {dept} at {landmark} with a {sla}-hour SLA."
        
    return {
        "found": True,
        "spoken_response": spoken,
        "ticket": ticket
    }
