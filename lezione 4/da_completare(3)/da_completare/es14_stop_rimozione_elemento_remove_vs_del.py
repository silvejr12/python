# ESERCIZIO 14 · Lezione 4 (Slicing con Passo [::2], [1::2], Inversione [::-1] e Check Palindromo)
# Collega: Lezione 2 (operatori logici and, ==) + Lezione 3 e introdurre (slicing con step, sum, len)
#
# Concetto Chiave da introdurre.pdf:
# La sintassi completa dello slicing è lista[inizio : fine : passo]
# - lista[::2] estrae gli elementi in posizione PARI (indice 0, 2, 4...)
# - lista[1::2] estrae gli elementi in posizione DISPARI (indice 1, 3, 5...)
# - lista[::-1] inverte l'intera lista al volo senza alterare l'originale
#
# Traccia Operativa:
# 1. Dato il flusso di byte di rete:
#    stream = [10, 85, 20, 90, 30, 95, 40, 100]
# 2. Estrai il canale dei byte a indici pari:
#    canale_pari = stream[::2]
# 3. Estrai il canale dei byte a indici dispari:
#    canale_dispari = stream[1::2]
# 4. Calcola la somma di ciascun canale con sum() e verifica se la somma dei dispari
#    è maggiore della somma dei pari.
# 5. Verifica se la seguente sequenza di controllo è PALINDROMA (cioè uguale se letta al contrario):
#    chiave = [0xAA, 0xBB, 0xCC, 0xBB, 0xAA]
#    - Confronta chiave con la sua inversione tramite slicing:
#      e_palindroma = (chiave == chiave[::-1])
# 6. Stampa i canali estratti e l'esito del test palindromo.

stream = [10, 85, 20, 90, 30, 95, 40, 100]
chiave = [170, 187, 204, 187, 170]

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE PER COMPLETARE L'ESERCIZIO 👇
# ------------------------------------------------------------

