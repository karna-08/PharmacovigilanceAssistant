import sqlite3
import json
from datetime import datetime

DB_PATH = "pharmacovigilance_audit.db"

def init_db():
    """Initializes the SQLite database table for audit logging and human-in-the-loop review."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            report_text TEXT NOT NULL,
            extracted_entities TEXT NOT NULL,
            classification TEXT NOT NULL,
            confidence_score REAL NOT NULL,
            review_status TEXT NOT NULL DEFAULT 'Pending Review',
            reviewer_notes TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_audit_log(report_text: str, entities: dict, classification: str, confidence_score: float) -> int:
    """Saves an incoming report analysis into the audit log database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    timestamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    entities_json = json.dumps(entities)
    
    cursor.execute("""
        INSERT INTO audit_logs (timestamp, report_text, extracted_entities, classification, confidence_score, review_status)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (timestamp, report_text, entities_json, classification, confidence_score, "Pending Review"))
    
    log_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return log_id

def get_audit_logs():
    """Retrieves all logged safety reports for audit and compliance review."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, timestamp, report_text, extracted_entities, classification, confidence_score, review_status, reviewer_notes FROM audit_logs ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    
    logs = []
    for r in rows:
        logs.append({
            "id": r[0],
            "timestamp": r[1],
            "report_text": r[2],
            "extracted_entities": json.loads(r[3]),
            "classification": r[4],
            "confidence_score": r[5],
            "review_status": r[6],
            "reviewer_notes": r[7]
        })
    return logs

def update_review_status(log_id: int, status: str, notes: str = None):
    """Updates the human review status (Approved / Rejected / Escalated) for a logged report."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("UPDATE audit_logs SET review_status = ?, reviewer_notes = ? WHERE id = ?", (status, notes, log_id))
    conn.commit()
    conn.close()
