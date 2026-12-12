def detect_language(text):
    t = str(text).lower()
    if any(w in t for w in [" las ", " los ", " una ", " para ", " estudiantes ", " escuelas "]): return "es"
    if any(w in t for w in [" les ", " des ", " une ", " et ", " entreprises ", " préparent "]): return "fr"
    return "en"
