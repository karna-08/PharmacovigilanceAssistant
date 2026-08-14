class AdverseEventClassifier:
    def __init__(self):
        # In a production scenario, you would load a trained Scikit-Learn model here using joblib/pickle
        pass

    def predict(self, report_text: str, extracted_entities: dict) -> str:
        """
        Classifies the adverse event report into Serious (High Priority) vs Non-Serious (Routine Monitoring),
        incorporating basic negation handling (e.g., 'no hospitalization required').
        """
        text_lower = report_text.lower()
        severity = extracted_entities.get("severity", "").lower()

        # Check for explicit negative indicators
        negation_phrases = [
            "no hospitalization", 
            "without hospitalization", 
            "no medical intervention", 
            "not severe", 
            "resolved naturally",
            "no hospitalization was required"
        ]
        
        has_negation = any(neg in text_lower for neg in negation_phrases)

        # Affirmative hospitalization check
        is_affirmatively_hospitalized = (
            "hospitalization" in text_lower or "hospitalized" in text_lower or "emergency room" in text_lower
        ) and not has_negation

        if is_affirmatively_hospitalized:
            return "Serious (High Priority)"

        # Serious indicators (when not negated)
        serious_indicators = ["fatal", "life-threatening", "liver failure", "death", "icu", "resuscitation"]
        for indicator in serious_indicators:
            if indicator in text_lower:
                return "Serious (High Priority)"

        # If severity is explicitly severe and not negated
        if severity == "severe" and "not severe" not in text_lower:
            return "Serious (High Priority)"

        # Default to Non-Serious for mild/moderate or negated reports
        return "Non-Serious (Routine Monitoring)"

# Singleton instance
classifier = AdverseEventClassifier()
