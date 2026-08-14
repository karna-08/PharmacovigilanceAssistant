from typing import TypedDict, List
from langgraph.graph import StateGraph, END

# Import our existing logic modules
from nlp_extractor import extract_safety_entities
from ml_classifier import classifier
from rag_engine import retrieve_relevant_documents, generate_ai_response
from verification_agent import verify_response_grounding

# 1. Define the State
class AgentState(TypedDict):
    report_text: str
    extracted: dict
    classification: str
    retrieved_docs: List[str]
    final_response: str
    verification_result: dict

# 2. Define the Nodes (Agents)
def safety_agent(state: AgentState):
    """Responsible for extracting entities and classifying severity."""
    report_text = state["report_text"]
    
    extracted = extract_safety_entities(report_text)
    classification = classifier.predict(report_text, extracted)
    
    return {"extracted": extracted, "classification": classification}

def document_agent(state: AgentState):
    """Responsible for searching the regulatory knowledge base."""
    # In a real graph, we might only search if the classification is 'Serious'
    # For now, we always search based on the report text
    docs = retrieve_relevant_documents(state["report_text"], k=2)
    return {"retrieved_docs": docs}

def generation_agent(state: AgentState):
    """Responsible for synthesizing all data into the final grounded response."""
    response = generate_ai_response(
        state["report_text"], 
        state["extracted"], 
        state["classification"], 
        state["retrieved_docs"]
    )
    return {"final_response": response}

def verification_agent(state: AgentState):
    """Responsible for verifying hallucination rate and source grounding."""
    v_result = verify_response_grounding(state["final_response"], state["retrieved_docs"])
    return {"verification_result": v_result}

# 3. Build the Graph
workflow = StateGraph(AgentState)

# Add our agent nodes
workflow.add_node("safety_agent", safety_agent)
workflow.add_node("document_agent", document_agent)
workflow.add_node("generation_agent", generation_agent)
workflow.add_node("verification_agent", verification_agent)

# Define the routing/edges
# Our workflow graph: Start -> Safety -> Document -> Generation -> Verification -> End
workflow.set_entry_point("safety_agent")
workflow.add_edge("safety_agent", "document_agent")
workflow.add_edge("document_agent", "generation_agent")
workflow.add_edge("generation_agent", "verification_agent")
workflow.add_edge("verification_agent", END)

# Compile the workflow into a runnable orchestrator
orchestrator = workflow.compile()

def run_pharmacovigilance_workflow(report_text: str) -> dict:
    """Helper function to invoke the graph."""
    initial_state = {
        "report_text": report_text,
        "extracted": {},
        "classification": "",
        "retrieved_docs": [],
        "final_response": "",
        "verification_result": {}
    }
    
    # Run the graph
    result = orchestrator.invoke(initial_state)
    return result
