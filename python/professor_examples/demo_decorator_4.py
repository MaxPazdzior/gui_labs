# ==============================================================================

def hallo(name: str = "Karl") -> str:
    
    def gruss():
        return "Gruss"
    
    def willkommen():
        return "Willkommen"

    if name == "Anna":
        return gruss()
    else:
        return willkommen()


g = hallo()
print(g)

# ==============================================================================