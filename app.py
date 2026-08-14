import streamlit as st
import requests
import json
import pandas as pd

BASE_API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Pharmacovigilance Intelligence AI", 
    page_icon="💊", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling
st.markdown("""
<style>
    /* Metric Cards */
    .metric-card {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 18px;
        text-align: center;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    }
    .metric-title {
        color: #94a3b8;
        font-size: 0.85rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    .metric-value {
        color: #f8fafc;
        font-size: 1.8rem;
        font-weight: 700;
        margin-top: 4px;
    }
    
    /* Entity Pills */
    .tag-drug {
        background-color: #0284c7;
        color: #ffffff;
        padding: 4px 10px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        display: inline-block;
        margin: 2px;
    }
    .tag-symptom {
        background-color: #d97706;
        color: #ffffff;
        padding: 4px 10px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        display: inline-block;
        margin: 2px;
    }
    .tag-severity {
        background-color: #dc2626;
        color: #ffffff;
        padding: 4px 10px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        display: inline-block;
        margin: 2px;
    }

    /* Result Containers */
    .agent-card {
        background-color: #1e293b;
        border-left: 4px solid #38bdf8;
        border-radius: 8px;
        padding: 16px;
        margin-bottom: 12px;
    }
</style>
""", unsafe_allow_html=True)

# Header Section
st.title("💊 AI-Powered Pharmacovigilance Intelligence Platform")
st.markdown("**Enterprise Life Sciences Safety Assistant** | Multi-Agent Orchestration • spaCy NER • FAISS RAG • Hallucination Verification")

# Top KPI Summary Banner
try:
    logs_resp = requests.get(f"{BASE_API_URL}/logs", timeout=2)
    logs_data = logs_resp.json().get("logs", []) if logs_resp.status_code == 200 else []
except Exception:
    logs_data = []

total_logs = len(logs_data)
serious_count = sum(1 for l in logs_data if "Serious" in l.get("classification", ""))
avg_confidence = (sum(l.get("confidence_score", 0.0) for l in logs_data) / total_logs * 100) if total_logs > 0 else 0.0

kpi1, kpi2, kpi3, kpi4 = st.columns(4)
with kpi1:
    st.markdown(f'<div class="metric-card"><div class="metric-title">Total Reports Analyzed</div><div class="metric-value">{total_logs}</div></div>', unsafe_allow_html=True)
with kpi2:
    st.markdown(f'<div class="metric-card"><div class="metric-title">Serious Safety Alerts</div><div class="metric-value">{serious_count}</div></div>', unsafe_allow_html=True)
with kpi3:
    st.markdown(f'<div class="metric-card"><div class="metric-title">Avg Grounding Score</div><div class="metric-value">{avg_confidence:.0f}%</div></div>', unsafe_allow_html=True)
with kpi4:
    st.markdown(f'<div class="metric-card"><div class="metric-title">Agent Network Status</div><div class="metric-value" style="color: #4ade80;">Active 🟢</div></div>', unsafe_allow_html=True)

st.markdown("---")

# Main Navigation Tabs
tab1, tab2, tab3 = st.tabs([
    "🧪 Live Safety Analysis & Agent Workflow", 
    "📋 Compliance Audit & Human Sign-Off", 
    "📊 Safety Analytics & Insights"
])

# ==================== TAB 1: LIVE ANALYSIS ====================
with tab1:
    st.subheader("1-Click Preset Test Scenarios")
    
    preset_col1, preset_col2, preset_col3 = st.columns(3)
    
    selected_preset = ""
    with preset_col1:
        if st.button("🚨 Scenario 1: Severe Hospitalization Case", use_container_width=True):
            selected_preset = "Patient developed severe headache and nausea after taking Drug X, requiring immediate hospitalization."
    with preset_col2:
        if st.button("🟢 Scenario 2: Expected Mild Reaction", use_container_width=True):
            selected_preset = "Patient reported experiencing mild rash and fatigue 2 hours after taking Drug X. No hospitalization required."
    with preset_col3:
        if st.button("⚠️ Scenario 3: Acute Complication", use_container_width=True):
            selected_preset = "A 45-year-old patient experienced severe dizziness and vomiting following administration of Drug X, raising concerns of acute liver failure."

    st.markdown("### Input Safety Narrative")
    report_input = st.text_area(
        "Paste or edit the adverse event report narrative:",
        value=selected_preset if selected_preset else "",
        height=130,
        placeholder="e.g., Patient developed severe headache and nausea after taking Drug X."
    )

    if st.button("🚀 Analyze Narrative Across Multi-Agent Graph", type="primary", use_container_width=True):
        if report_input.strip():
            # Animated Agent Execution Progress
            with st.status("Executing LangGraph Multi-Agent Orchestration...", expanded=True) as status:
                st.write("🔍 **Safety Agent**: Running spaCy NER & Extracting Medical Entities...")
                st.write("📊 **ML Classifier**: Evaluating Severity & Categorizing Risk Level...")
                st.write("📚 **Document Agent**: Embedding Query & Searching FAISS Vector DB...")
                st.write("🛡️ **Verification Agent**: Checking Source Grounding & Computing Hallucination Score...")
                
                try:
                    response = requests.post(f"{BASE_API_URL}/analyze", json={"report_text": report_input}, timeout=10)
                    if response.status_code == 200:
                        status.update(label="✅ Agentic Execution Complete!", state="complete", expanded=False)
                        data = response.json()
                        
                        st.markdown("---")
                        st.header(f"Safety Intelligence Summary (Audit Log #{data.get('log_id')})")
                        
                        # 3-Column Display
                        res_col1, res_col2, res_col3 = st.columns(3)
                        
                        with res_col1:
                            st.markdown("### 🧩 Extracted Entities")
                            entities = data.get("extracted_entities", {})
                            
                            drugs = entities.get("drugs", [])
                            symptoms = entities.get("symptoms", [])
                            severity = entities.get("severity", "Unknown")
                            
                            st.write("**Detected Drugs:**")
                            if drugs:
                                for d in drugs:
                                    st.markdown(f'<span class="tag-drug">💊 {d}</span>', unsafe_allow_html=True)
                            else:
                                st.caption("None detected")
                                
                            st.write("**Detected Symptoms:**")
                            if symptoms:
                                for s in symptoms:
                                    st.markdown(f'<span class="tag-symptom">⚠️ {s}</span>', unsafe_allow_html=True)
                            else:
                                st.caption("None detected")
                                
                            st.write("**Extracted Severity:**")
                            st.markdown(f'<span class="tag-severity">🔥 {severity}</span>', unsafe_allow_html=True)

                        with res_col2:
                            st.markdown("### 📊 ML Classification")
                            cls_val = data.get("classification", "Unknown")
                            if "Serious" in cls_val:
                                st.error(f"🚨 **{cls_val}**")
                            else:
                                st.success(f"🟢 **{cls_val}**")
                            st.caption("Categorized by Scikit-Learn / Transformer Model")

                        with res_col3:
                            st.markdown("### 🛡️ Verification & Grounding")
                            verification = data.get("verification_result", {})
                            is_grounded = verification.get("is_grounded", False)
                            confidence = verification.get("confidence_score", 0.0)
                            note = verification.get("verification_note", "")
                            
                            st.metric(label="Source Grounding Score", value=f"{confidence * 100:.0f}%")
                            if is_grounded:
                                st.success("✅ Grounded in FDA/ICH Sources")
                            else:
                                st.warning("⚠️ Low Confidence - Verification Advised")
                            st.caption(note)

                        st.markdown("---")
                        st.markdown("### 📄 RAG Generated Safety Assessment & Citations")
                        st.info(data.get("message", "No summary generated."))
                        
                    else:
                        status.update(label="❌ API Error", state="error")
                        st.error(f"Error from backend API: {response.status_code}")
                except requests.exceptions.ConnectionError:
                    status.update(label="❌ Server Connection Failed", state="error")
                    st.error("Failed to connect to backend server. Run `uvicorn main:app --reload` to start it.")
        else:
            st.warning("Please select a scenario or type a report narrative to analyze.")

# ==================== TAB 2: COMPLIANCE AUDIT ====================
with tab2:
    st.header("Compliance Audit Trail & Human-in-the-Loop Sign-Off")
    st.markdown("Under regulatory standards, AI-generated findings require human safety officer review and immutable logging.")
    
    if st.button("🔄 Refresh Audit Database"):
        st.rerun()
        
    try:
        logs_resp = requests.get(f"{BASE_API_URL}/logs")
        if logs_resp.status_code == 200:
            logs = logs_resp.json().get("logs", [])
            
            if not logs:
                st.info("No audit logs found. Run an analysis in Tab 1 to record entries here!")
            else:
                for log in logs:
                    status_badge = "🟡 Pending"
                    if log['review_status'] == 'Approved':
                        status_badge = "🟢 Approved"
                    elif log['review_status'] == 'Flagged':
                        status_badge = "🔴 Flagged"
                        
                    with st.expander(f"Log #{log['id']} | {log['timestamp']} | Classification: {log['classification']} | {status_badge}"):
                        st.markdown(f"**Report Narrative:** {log['report_text']}")
                        st.markdown(f"**Grounding Confidence Score:** `{log['confidence_score'] * 100:.0f}%`")
                        st.markdown(f"**Current Status:** `{log['review_status']}`")
                        if log.get('reviewer_notes'):
                            st.markdown(f"**Reviewer Notes:** *{log['reviewer_notes']}*")
                        
                        st.markdown("---")
                        col_a, col_b = st.columns(2)
                        with col_a:
                            if st.button(f"✅ Approve Report #{log['id']}", key=f"btn_app_{log['id']}"):
                                requests.post(f"{BASE_API_URL}/review/{log['id']}", json={"status": "Approved", "notes": "Approved by Qualified Person for Pharmacovigilance (QPPV)"})
                                st.success("Report Approved!")
                                st.rerun()
                        with col_b:
                            if st.button(f"🚨 Flag for Manual Escalation #{log['id']}", key=f"btn_flag_{log['id']}"):
                                requests.post(f"{BASE_API_URL}/review/{log['id']}", json={"status": "Flagged", "notes": "Escalated for medical safety review"})
                                st.warning("Report Escalated!")
                                st.rerun()
    except Exception as e:
        st.error(f"Could not load audit database: {e}")

# ==================== TAB 3: SAFETY ANALYTICS ====================
with tab3:
    st.header("📊 Pharmacovigilance Intelligence Analytics")
    
    if not logs_data:
        st.info("No safety report data available yet. Analyze a few reports to generate analytics charts!")
    else:
        df = pd.DataFrame(logs_data)
        
        col_chart1, col_chart2 = st.columns(2)
        
        with col_chart1:
            st.subheader("Event Risk Classification Breakdown")
            cls_counts = df['classification'].value_counts()
            st.bar_chart(cls_counts)
            
        with col_chart2:
            st.subheader("Human Sign-Off Status Distribution")
            status_counts = df['review_status'].value_counts()
            st.bar_chart(status_counts)
            
        st.subheader("Raw Compliance Log Data")
        st.dataframe(df[['id', 'timestamp', 'classification', 'confidence_score', 'review_status']], use_container_width=True)
