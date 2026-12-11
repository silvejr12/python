# ESERCIZIO 16 [BONUS] · Lezione 5 (Lettura File CSV con Ciclo for senza Moduli Esterni)
#
# Obiettivo Didattico:
# Scoprire che in Python un file aperto è un generatore iterabile!
# Non serve un ciclo while con .readline(): basta 'for riga in file:'.
#
# Traccia Operativa:
# 1. Variabili da inizializzare: percorso del file CSV e contatore per le righe di log analizzate.
# 2. Apertura sicura: apri il file con context manager in lettura ed escludi la riga iniziale di intestazione.
# 3. Ciclo di iterazione su file: scorri il file riga per riga sfruttando l'iterabilità nativa dell'oggetto file.
# 4. Parsing dei campi: per ogni riga, elimina i ritorni a capo, separa i valori per virgola ed estrai i campi richiesti.
# 5. Output finale: stampa la riga formattata per ciascun evento e il conteggio totale al termine.

# 1. Apri 'server_logs.csv' in lettura ("r") con 'with open("server_logs.csv", "r", encoding="utf-8") as f:'.
# 2. Salta la prima riga di intestazione usando 'next(f)' oppure leggendo la prima riga.
# 3. Usa un ciclo 'for riga in f:' per leggere una riga alla volta.
# 4. All'interno del ciclo:
#    - Rimuovi il '\n' finale con .strip()
#    - Trasforma la riga in una lista di campi con .split(",")
#    - Stampa un report formattato con ID, orario, hostname e stato.
# 5. Fuori dal ciclo stampa il conteggio totale dei record esaminati.

nome_file = "server_logs.csv"

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE CON WITH OPEN E FOR RIGA IN F 👇
# ------------------------------------------------------------
