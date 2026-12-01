import sqlite3
import os
import json
import random
from datetime import datetime, timedelta
from typing import List, Optional, Dict, Any

_default_db = os.path.join(os.path.dirname(__file__), "..", "nagarvani.db")
if os.environ.get("VERCEL") or os.environ.get("VERCEL_ENV"):
    _default_db = "/tmp/nagarvani.db"
DB_PATH = os.environ.get("DB_PATH", _default_db)

def get_db_connection():
    db_dir = os.path.dirname(os.path.abspath(DB_PATH))
    if db_dir:
        os.makedirs(db_dir, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, timeout=30.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA busy_timeout=5000;")
    return conn

def init_db():
    conn = get_db_connection()
    with conn:
        # Table: Tickets
        conn.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id TEXT PRIMARY KEY,
            ticket_number TEXT UNIQUE,
            department TEXT NOT NULL,
            grievance_type TEXT NOT NULL,
            landmark TEXT NOT NULL,
            ward TEXT NOT NULL,
            severity TEXT NOT NULL,
            status TEXT NOT NULL,
            transcript TEXT NOT NULL,
            detected_language TEXT NOT NULL,
            citizen_name TEXT NOT NULL,
            citizen_phone TEXT NOT NULL,
            sla_hours INTEGER NOT NULL,
            sla_deadline TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            resolution_notes TEXT,
            upvotes INTEGER DEFAULT 1,
            is_duplicate_clustered INTEGER DEFAULT 0,
            cluster_parent_id TEXT
        );
        """)
        
        # Table: Departments
        conn.execute("""
        CREATE TABLE IF NOT EXISTS departments (
            code TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            officer_in_charge TEXT NOT NULL,
            phone TEXT NOT NULL,
            sla_standard_hours INTEGER NOT NULL
        );
        """)
        
        # Insert default departments if empty
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM departments;")
        if cursor.fetchone()[0] == 0:
            departments_data = [
                ("SAN", "Sanitation & Solid Waste Management", "Shri S. R. Naidu", "+91 94401 23451", 24),
                ("ELEC", "Electrical & Street Lighting", "Er. K. Venkat Rao", "+91 94401 23452", 24),
                ("ROAD", "Roads, Pavements & Bridges", "Er. M. Praveen Kumar", "+91 94401 23453", 48),
                ("WATER", "Water Supply & Sewerage", "Smt. L. Sunitha Devi", "+91 94401 23454", 12),
                ("HEALTH", "Public Health & Vector Control", "Dr. A. Srinivasulu", "+91 94401 23455", 24),
                ("ENCROACH", "Town Planning & Encroachments", "Shri R. Bhaskar", "+91 94401 23456", 72)
            ]
            conn.executemany("""
            INSERT INTO departments (code, name, officer_in_charge, phone, sla_standard_hours)
            VALUES (?, ?, ?, ?, ?);
            """, departments_data)
    conn.close()

def generate_unique_ticket_number() -> str:
    conn = get_db_connection()
    cursor = conn.cursor()
    for _ in range(50):
        candidate = f"NV-{random.randint(1000, 9999)}"
        cursor.execute("SELECT 1 FROM tickets WHERE ticket_number = ?", (candidate,))
        if not cursor.fetchone():
            conn.close()
            return candidate
    candidate = f"NV-{random.randint(10000, 99999)}"
    conn.close()
    return candidate

def insert_ticket(ticket_dict: Dict[str, Any]) -> str:
    conn = get_db_connection()
    with conn:
        conn.execute("""
        INSERT INTO tickets (
            id, ticket_number, department, grievance_type, landmark, ward, severity,
            status, transcript, detected_language, citizen_name, citizen_phone,
            sla_hours, sla_deadline, created_at, updated_at, resolution_notes,
            upvotes, is_duplicate_clustered, cluster_parent_id
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            ticket_dict["id"],
            ticket_dict["ticket_number"],
            ticket_dict["department"],
            ticket_dict["grievance_type"],
            ticket_dict["landmark"],
            ticket_dict["ward"],
            ticket_dict["severity"],
            ticket_dict["status"],
            ticket_dict["transcript"],
            ticket_dict["detected_language"],
            ticket_dict["citizen_name"],
            ticket_dict["citizen_phone"],
            ticket_dict["sla_hours"],
            ticket_dict["sla_deadline"],
            ticket_dict["created_at"],
            ticket_dict["updated_at"],
            ticket_dict.get("resolution_notes"),
            ticket_dict.get("upvotes", 1),
            1 if ticket_dict.get("is_duplicate_clustered") else 0,
            ticket_dict.get("cluster_parent_id")
        ))
    conn.close()
    return ticket_dict["ticket_number"]

def get_all_tickets(limit: int = 50, department: Optional[str] = None, status: Optional[str] = None) -> List[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM tickets WHERE 1=1"
    params = []
    if department:
        query += " AND department = ?"
        params.append(department)
    if status:
        query += " AND status = ?"
        params.append(status)
    query += " ORDER BY created_at DESC LIMIT ?"
    params.append(limit)
    
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_ticket_by_number(ticket_number: str) -> Optional[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cleaned = ticket_number.strip().upper()
    if not cleaned.startswith("NV-") and cleaned.isdigit():
        cleaned = f"NV-{cleaned}"
        
    cursor.execute("SELECT * FROM tickets WHERE ticket_number = ? OR ticket_number LIKE ? LIMIT 1", 
                   (cleaned, f"%{cleaned}%"))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None

def update_ticket_status(ticket_number: str, new_status: str, notes: Optional[str] = None, officer: Optional[str] = None) -> bool:
    conn = get_db_connection()
    now_iso = datetime.utcnow().isoformat()
    note_entry = f"[{now_iso[:19]} - {officer or 'Officer'}]: {notes}" if notes else None
    
    with conn:
        cursor = conn.cursor()
        cursor.execute("SELECT resolution_notes FROM tickets WHERE ticket_number = ?", (ticket_number,))
        row = cursor.fetchone()
        if not row:
            conn.close()
            return False
            
        existing_notes = row["resolution_notes"] or ""
        combined_notes = (existing_notes + "\n" + note_entry).strip() if note_entry else existing_notes
        
        cursor.execute("""
        UPDATE tickets 
        SET status = ?, resolution_notes = ?, updated_at = ?
        WHERE ticket_number = ?
        """, (new_status, combined_notes, now_iso, ticket_number))
    
    conn.close()
    return True

def search_duplicate_tickets(department: str, landmark: str) -> Optional[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    words = [w.lower() for w in landmark.split() if len(w) > 3]
    if not words:
        conn.close()
        return None
        
    query = """
    SELECT * FROM tickets 
    WHERE department = ? 
    AND status IN ('Reported', 'Assigned', 'In Progress')
    ORDER BY created_at DESC LIMIT 10
    """
    cursor.execute(query, (department,))
    rows = cursor.fetchall()
    conn.close()
    
    for row in rows:
        row_landmark = row["landmark"].lower()
        if any(w in row_landmark for w in words):
            return dict(row)
    return None

def increment_ticket_upvote(ticket_id: str):
    conn = get_db_connection()
    with conn:
        conn.execute("UPDATE tickets SET upvotes = upvotes + 1 WHERE id = ?", (ticket_id,))
    conn.close()

def get_municipal_analytics() -> Dict[str, Any]:
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM tickets;")
    total = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM tickets WHERE status = 'Resolved';")
    resolved = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM tickets WHERE status IN ('Reported', 'Assigned', 'In Progress');")
    pending = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM tickets WHERE severity = 'Critical';")
    critical = cursor.fetchone()[0]
    
    cursor.execute("SELECT AVG(sla_hours) FROM tickets;")
    avg_sla = cursor.fetchone()[0] or 24.0
    
    cursor.execute("SELECT detected_language, COUNT(*) FROM tickets GROUP BY detected_language;")
    lang_rows = cursor.fetchall()
    languages = {row[0]: row[1] for row in lang_rows}
    
    cursor.execute("""
    SELECT d.name, d.code, d.officer_in_charge,
           COUNT(t.id) as active_tickets,
           SUM(CASE WHEN t.severity = 'Critical' THEN 1 ELSE 0 END) as critical_count,
           AVG(t.sla_hours) as avg_sla
    FROM departments d
    LEFT JOIN tickets t ON d.name = t.department AND t.status != 'Resolved'
    GROUP BY d.code;
    """)
    dept_rows = cursor.fetchall()
    departments = [
        {
            "name": r[0],
            "code": r[1],
            "officer_in_charge": r[2],
            "active_tickets": r[3] or 0,
            "critical_count": r[4] or 0,
            "avg_resolution_hours": round(r[5] or 24.0, 1)
        }
        for r in dept_rows
    ]
    
    conn.close()
    return {
        "total_tickets": total,
        "resolved_tickets": resolved,
        "pending_tickets": pending,
        "critical_tickets": critical,
        "resolution_rate": round((resolved / total * 100) if total > 0 else 0, 1),
        "avg_sla_hours": round(avg_sla, 1),
        "active_wards": 16,
        "languages_breakdown": languages,
        "departments": departments
    }
