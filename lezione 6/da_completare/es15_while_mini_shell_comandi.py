# ESERCIZIO 15 · Lezione 6 (Mini-Project: Shell Interattiva con while True)
# Obiettivo Didattico (Riepilogo Lezione 6):
# Realizzare una vera e propria REPL / Mini-Shell di amministrazione basata su 'while True'.
# Supporta un set di comandi:
# - 'ping <host>'    -> simula invio pacchetto
# - 'block <ip>'     -> aggiunge un IP alla blacklist
# - 'list'           -> mostra la blacklist attuale
# - 'help'           -> guida comandi
# - 'exit'           -> termina la shell con break
#
# Traccia Operativa:
# 1. Variabili da inizializzare: blacklist iniziale e lista di comandi da simulare.
# 2. Ciclo REPL: mantieni la shell in ascolto continuo gestendo ogni comando inserito.
# 3. Parsing ed esecuzione: interpreta i comandi supportati (ping, block, list) aggiornando lo stato della sicurezza.
# 4. Uscita pulita: termina la sessione alla ricezione del comando 'exit' tollerando righe vuote e comandi sconosciuti.

blacklist = []

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CICLO PER LA MINI-SHELL 👇
# ------------------------------------------------------------
