# ESERCIZIO 8 · Lezione 5 (Filtro e Popolazione di una Nuova Lista con .append())
# Obiettivo Didattico:
# Imparare il pattern di 'filtraggio sequenze': scorrere una lista originaria, valutare
# una condizione con 'if' e aggiungere gli elementi conformi a una NUOVA lista con '.append()'.
#
# Scenario:
# Un sensore invia una sequenza di byte trasmessi. Alcuni valori sono corrotti (valori negativi o nulli).
# Vogliamo estrarre solo i pacchetti validi (> 0).
#
# Traccia Operativa:
# 1. Variabili da inizializzare: dataset pacchetti grezzi (con valori spuri) e nuova lista vuota per i pacchetti validi.
# 2. Ciclo di iterazione: scorri tutti i pacchetti con un ciclo for.
# 3. Filtraggio e popolazione: se il valore è strettamente positivo (> 0), inseriscilo nella nuova lista.
# 4. Output finale: mostra a video la lista originaria, la lista ripulita e il numero di pacchetti anomali scartati.

pacchetti_grezzi = [120, -5, 450, 0, -12, 380, 290, -1, 512, 0]
pacchetti_validi = []
# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE 👇
# ------------------------------------------------------------
for i in pacchetti_grezzi:
    if i > 0 :
        pacchetti_validi.append(i)

pacchetti_scartati= len(pacchetti_grezzi) - len(pacchetti_validi)

print("lista originaria:",pacchetti_grezzi)
print("lista ripilita:", pacchetti_validi)
print("lista p anomali:", pacchetti_scartati)