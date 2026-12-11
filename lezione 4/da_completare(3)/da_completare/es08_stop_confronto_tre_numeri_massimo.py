# ESERCIZIO 8 · Lezione 4 (Rotazione Ciclica con Slicing & La Trappola di .reverse())
# Collega: Lezione 2 (type, operatore ==) + Lezione 3 e introdurre (slicing [k:], [:k], [::-1], .reverse, .copy)
#
# Scenario Mentale:
# Dobbiamo manipolare una sequenza di pacchetti di rete:
# buffer = [10, 20, 30, 40, 50, 60, 70]
#
# Concetto 1 - Rotazione Ciclica senza cicli:
# Vogliamo ruotare la lista verso sinistra di k=3 posizioni.
# Gli elementi dall'indice 3 alla fine (buffer[3:]) devono venire PRIMA,
# seguiti dagli elementi dall'inizio fino all'indice 3 escluso (buffer[:3]).
#
# Concetto 2 - La Trappola di .reverse():
# In Python, lista.reverse() inverte la lista SUL POSTO e NON RESTITUISCE NULLA (restituisce None!).
# Al contrario, lo slicing buffer[::-1] crea una NUOVA lista invertita al volo!
#
# Traccia Operativa:
# 1. Esegui la rotazione di k=3 posizioni tramite slicing:
#    ruotata = buffer[3:] + buffer[:3]
# 2. Crea una copia indipendente di 'ruotata' usando .copy():
#    copia_ruotata = ruotata.copy()
# 3. Prova a invertire la lista con il metodo:
#    esito_metodo = copia_ruotata.reverse()
#    (Verifica cosa contiene 'esito_metodo': stampa type(esito_metodo) e il suo valore).
# 4. Ora inverti 'ruotata' usando invece lo slicing con passo negativo [::-1]:
#    inversa_slicing = ruotata[::-1]
# 5. Verifica se 'copia_ruotata' (invertita con .reverse) e 'inversa_slicing' (invertita con [::-1])
#    hanno lo stesso contenuto usando l'operatore ==:
#    salva il risultato in 'sono_uguali'.

buffer = [10, 20, 30, 40, 50, 60, 70]
print(f"Buffer originale: {buffer}")

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE PER COMPLETARE L'ESERCIZIO 👇
# ------------------------------------------------------------

