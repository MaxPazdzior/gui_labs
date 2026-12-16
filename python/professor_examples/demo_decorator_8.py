# ==============================================================================

import time

# ==============================================================================

def log_mit_zeitmessung(func):
    def wrapper(*args, **kwargs):
        print(f"[LOG] Aufruf '{func.__name__}' mit args={args}, kwargs={kwargs}")
        start = time.perf_counter()
        ergebnis = func(*args, **kwargs)
        dauer = time.perf_counter() - start
        print(f"[LOG] Rückgabewert von '{func.__name__}': {ergebnis}")
        print(f"[TIME] '{func.__name__}' dauerte {dauer:.4f} s")
        return ergebnis
    return wrapper


@log_mit_zeitmessung
def berechne(n: int) -> int:
    """Simuliert intensive Berechnung."""
    return sum(i * i for i in range(n))

for wert in range(10_000_000, 100_000_000, 10_000_000):
    ergebnis = berechne(wert)
    print(f"Aufruf mit {wert:=15_} => {ergebnis:35_}")

# ==============================================================================

# ==============================================================================
# ZEILE-FÜR-ZEILE-ERKLÄRUNG DES CODES
# ==============================================================================
#
# Zeile 1 & 5 & 28:
#   # ===... -> Dienen nur als optische Trennlinien (Kommentare). Python ignoriert sie.
#
# Zeile 3:
#   import time -> Lädt das eingebaute Python-Modul 'time', um später präzise die Zeit zu messen.
#
# --- DER DECORATOR (log_mit_zeitmessung) ---
#
# Zeile 7:
#   def log_mit_zeitmessung(func): -> Definiert den Decorator. Er nimmt eine Funktion ('func') als Eingabe entgegen.
#
# Zeile 8:
#   def wrapper(*args, **kwargs): -> Erstellt eine innere Hüll-Funktion. '*args' und '**kwargs' sorgen dafür,
#                                    dass der Decorator mit beliebig vielen Argumenten der Originalfunktion klarkommt.
#
# Zeile 9:
#   print(f"[LOG] Aufruf '{func.__name__}' ...") -> Gibt den Namen der aufgerufenen Funktion ('func.__name__')
#                                                  sowie die übergebenen Werte aus.
#
# Zeile 10:
#   start = time.perf_counter() -> Startet eine hochpräzise Stoppuhr direkt vor der eigentlichen Berechnung.
#
# Zeile 11:
#   ergebnis = func(*args, **kwargs) -> Führt die eigentliche Funktion (hier 'berechne') mit den übergebenen
#                                       Werten aus und speichert das Resultat in 'ergebnis'.
#
# Zeile 12:
#   dauer = time.perf_counter() - start -> Stoppt die Zeit, indem die Startzeit von der aktuellen Zeit abgezogen wird.
#
# Zeile 13:
#   print(f"[LOG] Rückgabewert ...") -> Gibt das berechnete Ergebnis im Terminal aus.
#
# Zeile 14:
#   print(f"[TIME] ... {dauer:.4f} s") -> Gibt die gemessene Dauer aus. ':.4f' rundet auf 4 Nachkommastellen.
#
# Zeile 15:
#   return ergebnis -> Gibt das eigentliche Ergebnis der Funktion nach außen weiter, damit das Hauptprogramm
#                      damit weiterarbeiten kann.
#
# Zeile 16:
#   return wrapper -> Der Decorator gibt die fertige Hüll-Funktion zurück, die nun die Originalfunktion ersetzt.
#
# --- DIE FUNKTION & ANWENDUNG ---
#
# Zeile 19:
#   @log_mit_zeitmessung -> Wendet den Decorator auf die direkt darunter stehende Funktion 'berechne' an.
#
# Zeile 20:
#   def berechne(n: int) -> int: -> Definiert die Funktion. ': int' und '-> int' sind Typ-Hinweise (Eingabe & Rückgabe sind Ganzzahlen).
#
# Zeile 21:
#   """Simuliert intensive Berechnung.""" -> Ein Docstring, der kurz beschreibt, was die Funktion tut.
#
# Zeile 22:
#   return sum(i * i for i in range(n)) -> Berechnet die Summe aller Quadratzahlen von 0 bis n-1 und gibt sie zurück.
#
# --- DIE SCHLEIFE ZUM TESTEN ---
#
# Zeile 24:
#   for wert in range(10_000_000, 100_000_000, 10_000_000): -> Startet eine Schleife. Sie zählt von 10 Mio. bis
#                                                              90 Mio. in 10er-Millionen-Schritten (Unterstriche dienen nur der Lesbarkeit).
#
# Zeile 25:
#   ergebnis = berechne(wert) -> Ruft die dekorierte Funktion auf. Dadurch startet automatisch das Logging und die Zeitmessung.
#
# Zeile 26:
#   print(f"Aufruf mit {wert:=15_} => {ergebnis:35_}") -> Gibt Wert und Ergebnis formatiert aus.
#                                                        ':=15_' und ':35_' reservieren feste Zeichenbreiten (rechtsbündig)
#                                                        und setzen Unterstriche als Tausendertrennzeichen.

# ==============================================================================