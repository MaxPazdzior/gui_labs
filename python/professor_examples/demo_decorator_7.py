# ==============================================================================

def log_mit_ergebnis(func):
    def wrapper(*args, **kwargs):   # --> *args = Tupel | **kwargs = Dict
        print(f"[LOG] Aufruf '{func.__name__}' mit args={args}, kwargs={kwargs}")
        ergebnis = func(*args, **kwargs)
        print(f"[LOG] Rückgabewert von '{func.__name__}': {ergebnis}")
        return ergebnis
    return wrapper

@log_mit_ergebnis
def berechne_brutto(netto: float, mwst: float = 0.19) -> float:
    """Berechnet den Bruttopreis aus einem Nettopreis."""
    return round(netto * (1 + mwst), 2)

netto = 100.0
preis = berechne_brutto(netto, mwst=0.07)
print(f"Nettopreis:{netto:.2f}€ => Endpreis:{preis:.2f}€")

# ==============================================================================