# ESERCIZIO 12 · Lezione 5 (Algoritmo Minimo e Massimo senza Funzioni Predefinite)
# Obiettivo Didattico:
# Capire l'algoritmo classico di ricerca del Minimo e del Massimo:
# - Si inizializza min e max con il PRIMO elemento della lista [0].
# - Si scorrono i restanti elementi con il for: se un elemento è maggiore del max attuale, diventa il nuovo max!
#
# Scenario:
# Analisi termica dei rack del Data Center.
#
# Traccia Operativa:
# 1. Variabili da inizializzare: lista temperature, variabile per il minimo e per il massimo (impostate sul primo elemento).
# 2. Ciclo di iterazione: scorri le temperature con un ciclo for (senza usare le funzioni native min o max).
# 3. Aggiornamento estremi: confronta il valore corrente e aggiorna il minimo se trovi un valore minore, o il massimo se maggiore.
# 4. Output finale: stampa la temperatura minima, la massima e l'escursione termica complessiva calcolata.

temperature = [38.5, 42.1, 35.8, 51.4, 47.9, 36.2, 53.0, 44.7]

# Inizializzazione con il primo elemento
min_temp = temperature[0]
max_temp = temperature[0]

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CICLO FOR 👇
# ------------------------------------------------------------
