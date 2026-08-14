from fastapi import FastAPI
from pydantic import BaseModel
from agent_orchestrator import run_pharmacovigilance_workflow
from database import init_db, save_audit_log, get_audit_logs, update_review_status
from typing import Optional

app = FastAPI(
    title="Pharmacovigilance Intelligence API",
    description="Backend API for the AI-Powered Pharmacovigilance Assistant",
    version="1.0.0"
)

@app.on_event("startup")
def on_startup():
    init_db()

class ReportRequest(BaseModel):
    report_text: str

class ReviewRequest(BaseModel):
    status: str  # e.g., 'Approved', 'Rejected', 'Escalated'
    notes: Optional[str] = None

class ReportResponse(BaseModel):
    status: str
    log_id: int
    message: str
    extracted_entities: dict
    classification: str
    verification_result: dict

@app.get("/")
def read_root():
    return {"message": "Welcome to the Pharmacovigilance Intelligence API. Go to /docs for the Swagger UI."}

@app.post("/analyze", response_model=ReportResponse)
def analyze_report(request: ReportRequest):
    # Phase 7: Execute the LangGraph Multi-Agent Workflow
    result_state = run_pharmacovigilance_workflow(request.report_text)
    
    # Audit Logging: Save to SQLite database
    v_result = result_state.get("verification_result", {})
    confidence = v_result.get("confidence_score", 0.0)
    
    log_id = save_audit_log(
        report_text=request.report_text,
        entities=result_state["extracted"],
        classification=result_state["classification"],
        confidence_score=confidence
    )
    
    return ReportResponse(
        status="success",
        log_id=log_id,
        message=result_state["final_response"],
        extracted_entities=result_state["extracted"],
        classification=result_state["classification"],
        verification_result=v_result
    )

@app.get("/logs")
def fetch_logs():
    return {"logs": get_audit_logs()}

@app.post("/review/{log_id}")
def review_log(log_id: int, review: ReviewRequest):
    update_review_status(log_id, review.status, review.notes)
    return {"status": "success", "message": f"Log #{log_id} updated to '{review.status}'"}
