# ESERCIZIO 9 · Lezione 6 (L'Istruzione continue: Saltare Iterazioni Anomale)
# Obiettivo Didattico:
# Comprendere la differenza tra 'break' (uccide l'intero ciclo) e 'continue'
# (salta immediatamente alla prossima iterazione, ignorando il resto del corpo).
#
# Scenario:
# Una sonda di temperatura registra letture. Valori negativi estremi (< -50) o nulli sono errori di sonda
# e devono essere ignorati senza interrompere l'analisi.
#
# Traccia Operativa:
# 1. Variabili da inizializzare: indice di scorrimento campioni, accumulatore per valori validi e contatore campioni conformi.
# 2. Ciclo di scansione: scorri sequenzialmente la lista dei dati sensoriali.
# 3. Salto iterazione (continue): aggiorna l'indice e, se il dato è anomalo, salta immediatamente alla prossima iterazione.
# 4. Accumulo e output: accumula solo i campioni validi e calcola alla fine la temperatura media corretta.

letture_sensore = [22.5, -99.0, 24.1, 23.8, -1.0, 25.0, 22.9]
indice = 0
somma_valide = 0
conteggio_valide = 0

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CICLO CON CONTINUE 👇
# ------------------------------------------------------------
