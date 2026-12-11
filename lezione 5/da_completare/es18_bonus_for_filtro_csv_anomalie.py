# ESERCIZIO 18 [BONUS] · Lezione 5 (Filtro Log CSV: for + if per Isolamento Nodi Anomali)
#
# Obiettivo Didattico:
# Combinare la lettura del file CSV con la logica condizionale (for + if) per filtrare
# record specifici e popolare nuove liste di sicurezza (eventi anomali e blacklist IP).
#
# Traccia Operativa:
# 1. Variabili da inizializzare: liste vuote per collezionare gli eventi anomali e gli IP sospetti.
# 2. Apertura e lettura: apri il file CSV e itera sui record saltando l'intestazione.
# 3. Filtro di sicurezza (if): intercetta i record con stato non nominale (diverso da OK), collezionali ed estrai l'IP senza duplicazioni.
# 4. Output finale: stampa l'elenco degli allarmi generati, il totale incidenti e la blacklist degli IP da investigare.

import csv

nome_file = "server_logs.csv"
eventi_anomali = []
ip_sospetti = []

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE CON FOR E IF DI FILTRO 👇
# ------------------------------------------------------------
