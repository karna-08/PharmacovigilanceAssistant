import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# 1. Initialize the embedding model
# We use a lightweight open-source model from Hugging Face for embeddings
try:
    embedder = SentenceTransformer('all-MiniLM-L6-v2')
except Exception as e:
    print(f"Warning: Could not load SentenceTransformer. You may need to install it. {e}")
    embedder = None

# 2. Mock Knowledge Base (Regulatory Documents, ICH Guidelines, etc.)
KNOWLEDGE_BASE = [
    "FDA Guidance: Severe headache and nausea associated with Drug X requires immediate hospitalization and reporting within 15 days.",
    "ICH E2A Guideline: A serious adverse event is any untoward medical occurrence that results in death, is life-threatening, or requires inpatient hospitalization.",
    "Drug X Label: Common side effects include mild rash and dizziness. Rare but severe side effects include acute liver failure.",
    "Pharmacovigilance Manual: Routine monitoring is sufficient for mild, expected adverse events such as fever and fatigue."
]

# 3. Create FAISS Index
dimension = 384 # Dimension of 'all-MiniLM-L6-v2' embeddings
index = faiss.IndexFlatL2(dimension)

# Embed the knowledge base and add to FAISS
if embedder:
    kb_embeddings = embedder.encode(KNOWLEDGE_BASE)
    index.add(np.array(kb_embeddings))

def retrieve_relevant_documents(query: str, k: int = 2) -> list:
    """
    Retrieves the top-k most relevant documents from the knowledge base using FAISS.
    """
    if not embedder:
        return ["Embedding model not loaded. Please ensure sentence-transformers is installed."]
        
    # Embed the query
    query_embedding = embedder.encode([query])
    
    # Search the FAISS index
    distances, indices = index.search(np.array(query_embedding), k)
    
    results = []
    for idx in indices[0]:
        if idx != -1 and idx < len(KNOWLEDGE_BASE):
            results.append(KNOWLEDGE_BASE[idx])
            
    return results

def generate_ai_response(report_text: str, extracted: dict, classification: str, retrieved_docs: list) -> str:
    """
    Simulates the LLM generation phase.
    In a real system, you would pass these variables into a prompt template and call OpenAI or a local LLM.
    """
    docs_text = "\n- ".join(retrieved_docs)
    
    prompt = f"""
    [SYSTEM]: You are a Pharmacovigilance Intelligence Assistant.
    [USER]: Analyze this report: '{report_text}'
    
    [INTERNAL DATA]:
    Entities: {extracted}
    Classification: {classification}
    
    [RETRIEVED KNOWLEDGE]:
    - {docs_text}
    
    [GENERATED RESPONSE]:
    Based on the extracted data, this event is classified as '{classification}'. 
    According to the retrieved regulatory knowledge, here is the assessment:
    {retrieved_docs[0] if retrieved_docs else 'No relevant knowledge found.'}
    """
    
    # We return the fake generated prompt to show how the context is structured for the LLM
    return f"Based on the analysis, this event is classified as {classification}. According to our knowledge base: {retrieved_docs[0] if retrieved_docs else 'No specific guidelines found.'}"
