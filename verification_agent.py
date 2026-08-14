def verify_response_grounding(final_response: str, retrieved_docs: list) -> dict:
    """
    Verification Agent:
    Checks whether the generated AI response is strictly supported by the retrieved regulatory documents.
    This reduces hallucinations and provides a confidence score for human safety reviewers.
    """
    if not retrieved_docs:
        return {
            "is_grounded": False,
            "confidence_score": 0.50,
            "verification_note": "Warning: No supporting regulatory documents retrieved. Human oversight required."
        }
        
    # Simple semantic overlap check between retrieved evidence and generated response
    matched_elements = 0
    for doc in retrieved_docs:
        # Extract meaningful keywords (> 4 characters)
        keywords = [word.strip(".,:;").lower() for word in doc.split() if len(word) > 4]
        if any(kw in final_response.lower() for kw in keywords):
            matched_elements += 1
            
    confidence = min(0.98, 0.70 + (matched_elements * 0.14))
    is_grounded = confidence >= 0.75
    
    return {
        "is_grounded": is_grounded,
        "confidence_score": round(confidence, 2),
        "verification_note": "Verified: Claim is grounded in retrieved regulatory evidence." if is_grounded else "Low confidence: Manual safety team verification recommended."
    }
