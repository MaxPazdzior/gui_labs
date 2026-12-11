# ==============================================================================

def hallo(name: str = "Karl") -> str:   # Wenn man nichts angibt, würde Karl verwendet werden als Default
    print("Hier ist die Funktion 'hallo'")
    print(f"Hallo {name}")
    
    def gruss():    # Hier haben wir eine Funktion in einer Funktion
        return "Gruss"
    
    def willkommen():
        return "Willkommen"

    print(gruss())
    print(willkommen())

    print("Hier ist die Funktion 'hallo' fertig")


hallo("Anna")

# ==============================================================================