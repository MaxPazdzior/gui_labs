# ==============================================================================

def log_aufruf(func):
    def wrapper():
        print(f"[LOG] Starte Funktion '{func.__name__}'")
        func()
        print(f"[LOG] Beende Funktion '{func.__name__}'")
    return wrapper


@log_aufruf
def datenbank_verbinden():
    print("Verbindung zur Datenbank aufgebaut")

datenbank_verbinden()

# ==============================================================================