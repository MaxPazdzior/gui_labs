# ==============================================================================

def hochzaehlen(wert: int) -> int:
    return wert + 1

def herunterzaehlen(wert: int) -> int:
    return wert -1

def rechnen(funktion, x: int) -> int:
    ergebnis = funktion(x)
    return ergebnis

i = 3
ergebnis = rechnen(hochzaehlen,i)
print(ergebnis)

ergebnis = rechnen(herunterzaehlen,i)
print(ergebnis)

print("="*20)
print(f"Vorher: {i}\nNachher {rechnen(hochzaehlen,i)}")
print("="*20)

# ==============================================================================