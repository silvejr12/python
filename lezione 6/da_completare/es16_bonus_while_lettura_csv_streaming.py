# ESERCIZIO 16 [BONUS] · Lezione 6 (Lettura Stream CSV con while e readline)
#
# Obiettivo Didattico:
# Imparare la tecnica di streaming a basso livello con 'while True' e 'f.readline()'.
# Quando un file finisce, readline() restituisce una stringa vuota "": è il segnale per fare break!
#
# Traccia Operativa:
# 1. Variabili da inizializzare: nome del file CSV, contatore dei pacchetti bloccati e contatore righe totali.
# 2. Apertura e salto header: apri il file con context manager ed estrai la prima riga di intestazione.
# 3. Ciclo di streaming con EOF: leggi una riga alla volta con un ciclo while e interrompilo non appena ricevi la stringa vuota (EOF).
# 4. Parsing e filtri: separa i campi per virgola e, se l'azione corrisponde a 'DENY', incrementa i blocchi e stampa l'avviso.
# 5. Output finale: stampa il riepilogo complessivo delle righe scansionate e dei pacchetti bloccati.

# 1. Apri 'connessioni_firewall.csv' con 'with open(nome_file, "r") as f:'.
# 2. Leggi l'header prima del ciclo con 'header = f.readline()'.
# 3. Usa un ciclo 'while True:':
#    - Leggi la riga successiva con 'riga = f.readline()'
#    - Se riga == "": fai 'break' (fine del file!)
#    - Pulisci la riga con .strip() e separala con .split(",")
#    - Se il campo 'azione' (campi[4]) è "DENY", incrementa 'totale_bloccate' e segnala il blocco.
# 4. Al termine stampa il riepilogo delle righe totali e dei blocchi.

nome_file = "connessioni_firewall.csv"
totale_bloccate = 0
righe_lette = 0

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CICLO WHILE CON READLINE 👇
# ------------------------------------------------------------
