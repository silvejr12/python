# ESERCIZIO 3 · Lezione 6 (Iterazione Indeterminata: Accumulo fino a Soglia Limite)
# Obiettivo Didattico:
# Comprendere l'iterazione INDETERMINATA: non sappiamo in quanti passi raggiungeremo l'obiettivo.
# Il ciclo continua a girare finché una condizione matematica rimane vera.
#
# Scenario:
# Un processo di backup copia blocchi di dati di dimensione crescente (1 MB, 2 MB, 3 MB, ...).
# Lo spazio massimo consentito sul volume di staging è di 50 MB.
# Quanti blocchi riusciremo a salvare prima di saturare o superare i 50 MB?
#
# Traccia Operativa:
# 1. Variabili da inizializzare: accumulatore spazio occupato, contatore blocchi e capienza limite del volume.
# 2. Ciclo di iterazione: continua ad archiviare finché l'aggiunta del prossimo blocco non supera la capienza consentita.
# 3. Elaborazione nel ciclo: incrementa lo spazio usato, aggiorna i blocchi salvati e aumenta la dimensione per il giro successivo.
# 4. Output finale: stampa il riassunto con blocchi archiviati, megabyte occupati e spazio residuo disponibile.

spazio_usato = 0
dimensione_blocco = 1
blocchi_salvati = 0
LIMITE = 50

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CICLO WHILE 👇
# ------------------------------------------------------------
