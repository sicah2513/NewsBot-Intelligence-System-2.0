import re
PATTERNS = [r"\b(?:City|District|Community Clinic|College|Regional Manufacturers|Researchers|Engineers|Officials)\b"]
def extract_entities(text):
    """Lightweight rule-based entity candidates; install spaCy model for richer NER."""
    found = []
    for pattern in PATTERNS: found.extend(re.findall(pattern, text))
    return sorted(set(found))
