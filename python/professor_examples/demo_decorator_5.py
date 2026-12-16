# ==============================================================================

import time

# ==============================================================================


def dekoration(funktion):
        def deko_funktion():
            start = time.time()
            print("deko_funktion vor dem eigentlichen Funktionsaufruf")
            funktion()
            print("deko_funktion nach dem eigentlichen Funktionsaufruf")
            ende = time.time()
            print(f"Dauer: {ende - start:.4f} s")
        return deko_funktion


@dekoration # -> Verbindet beide Funktionen miteinander per "@" muss immer vor der Funktion sitzen, die man verpacken will
def meine_test_funktion():
    print("meine_test_funktion")


print("\nMit Deko")
# meine_test_funktion = dekoration(meine_test_funktion)
meine_test_funktion()

# ==============================================================================