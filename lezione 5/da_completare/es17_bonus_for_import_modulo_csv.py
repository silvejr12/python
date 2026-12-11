# ESERCIZIO 17 [BONUS] · Lezione 5 (Modulo 'import csv' e Pattern Accumulatore nel for)
#
# Obiettivo Didattico:
# Imparare a usare la libreria standard 'import csv' che converte automaticamente ogni riga
# del file in una LISTA di stringhe Python, ed integrare il pattern accumulatore.
#
# Traccia Operativa:
# 1. Variabili da inizializzare: import modulo csv, nome file, accumulatore volume byte e contatore righe.
# 2. Apertura e reader: apri il file, istanzia il lettore CSV e salta la riga di intestazione.
# 3. Ciclo di iterazione: scorri i record con il ciclo for (ogni riga è già una lista di campi).
# 4. Casting ed accumulo: converti il campo byte in valore numerico e incrementa l'accumulatore.
# 5. Output finale: calcola la media per sessione e stampa totale record, volume in byte/KB e media.

# 1. Importa il modulo nativo 'csv'.
# 2. Inizializza 'totale_byte = 0' e 'righe_lette = 0'.
# 3. Apri 'server_logs.csv' con 'with open(...) as f:'.
# 4. Crea l'oggetto reader con 'lettore = csv.reader(f)'.
# 5. Salta l'header con 'next(lettore)'.
# 6. Con un ciclo 'for record in lettore:':
#    - Converti il campo dei byte (record[6]) in intero: int(record[6])
#    - Aggiungilo all'accumulatore 'totale_byte'
#    - Incrementa 'righe_lette'.
# 7. Calcola e stampa la media dei byte per singola transazione.

import csv

nome_file = "server_logs.csv"
totale_byte = 0
righe_lette = 0

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE CON CSV.READER E FOR 👇
# ------------------------------------------------------------
