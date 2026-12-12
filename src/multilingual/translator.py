class Translator:
    """Translation adapter placeholder. No external translation API is called."""
    def translate(self, text, target_language="en"):
        return {"text": text, "target_language": target_language, "translated": False, "notice": "Translation provider is not configured. Original text is returned unchanged."}
