# ESERCIZIO 5 · Lezione 4 (Pipeline Dati: Sanificazione Stringhe, Split CSV e Slicing Liste)
# Collega: Lezione 2 (.strip, .lower, .split) + Lezione 3 e introdurre (liste, slicing [1:], [0], [-1], in, len)
#
# Scenario Mentale:
# Riceviamo da una sonda di rete una riga di testo grezza in formato CSV con spazi superflui e maiuscole disordinate:
# raw_csv = "  HOST,IP_ADDR,PORTA,STATO  "
# e una riga con i dati di un server:
# raw_data = "  srv-database , 192.168.1.50 , 3306 , ACTIVE  "
#
# Traccia Operativa:
# 1. Pipeline di Pulizia (Chaining Lezione 2):
#    - Pulisci 'raw_csv' togliendo gli spazi esterni con .strip(), converti tutto in minuscolo con .lower(),
#      e dividi i campi separati da virgola con .split(",").
#    - Salva il risultato nella lista 'header'.
#    - Fai la stessa cosa su 'raw_data': .strip().lower().split(",") e salva nella lista 'record'.
#
# 2. Elaborazione Array (Lezione 3 & introdurre.pdf):
#    - Mostra il numero di campi dell'header tramite len(header).
#    - Verifica con l'operatore 'in' se il campo obbligatorio "porta" è presente in 'header':
#      salva il risultato (True/False) in 'ha_porta'.
#    - Estrai con slicing [1:] tutti i campi di 'record' escludendo il primo (il nome host):
#      salva in 'dati_senza_host'.
#    - Estrai il primo elemento con [0] e l'ultimo con [-1] da 'record'.
#    - Scambia di posto il primo e l'ultimo elemento di 'record' SENZA loop:
#      (suggerimento: salva record[0] in una variabile temporanea, riassegna record[0] = record[-1], e record[-1] = temp).
#
# 3. Stampa il report con i risultati ottenuti.

raw_csv = "  HOST,IP_ADDR,PORTA,STATO  "
raw_data = "  srv-database , 192.168.1.50 , 3306 , ACTIVE  "

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE PER COMPLETARE L'ESERCIZIO 👇
# ------------------------------------------------------------

