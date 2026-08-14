import spacy

# Try to load the spaCy model. If it fails, we provide a helpful error message.
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    raise OSError("Please download the spaCy model first by running: python -m spacy download en_core_web_sm")

def extract_safety_entities(text: str):
    """
    Extracts relevant pharmacovigilance entities from the given text.
    For this initial phase, we will use basic NER and keyword matching.
    """
    doc = nlp(text)
    
    extracted = {
        "drugs": [],
        "adverse_events": [],
        "symptoms": [],
        "severity": "Unknown"
    }
    
    # 1. Basic NER for potential drugs (spaCy might tag them as ORG or PRODUCT depending on the context)
    for ent in doc.ents:
        if ent.label_ in ["PRODUCT", "ORG", "PERSON"]:  # Very naive fallback for drug names
            extracted["drugs"].append(ent.text)
            
    # 2. Rule-based / Keyword extraction for Adverse Events & Symptoms
    # In a real scenario, this would be replaced by a specialized model like ClinicalBERT or SciSpacy
    symptom_keywords = ["headache", "nausea", "dizziness", "rash", "fever", "pain", "fatigue", "vomiting"]
    for token in doc:
        if token.text.lower() in symptom_keywords:
            extracted["symptoms"].append(token.text.lower())
            extracted["adverse_events"].append(token.text.lower())  # Keeping it simple for now
            
    # 3. Severity detection
    severity_keywords = ["severe", "mild", "moderate", "fatal", "life-threatening"]
    for token in doc:
        if token.text.lower() in severity_keywords:
            extracted["severity"] = token.text.capitalize()
            break  # Just grab the first one found
            
    # Deduplicate lists
    extracted["drugs"] = list(set(extracted["drugs"]))
    extracted["adverse_events"] = list(set(extracted["adverse_events"]))
    extracted["symptoms"] = list(set(extracted["symptoms"]))

    return extracted
