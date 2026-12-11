# ESERCIZIO 15 · Lezione 5 (Mini-Project: Audit Flussi di Rete e Calcolo Statistiche)
# Obiettivo Didattico (Riepilogo Lezione 5):
# Integrare insieme:
# - for su lista di record (tuple)
# - accumulatori di somma (volume totale byte)
# - contatori condizionali (pacchetti conformi vs pacchetti anomali)
# - filtro e creazione di una nuova lista di IP da isolare con .append()
# - calcolo media finale e report tabellare riassuntivo.
#
# Scenario:
# Abbiamo una serie di transazioni di rete registrate dal firewall:
# (ip_sorgente, protocollo, byte_trasmessi, flag_anomalia)
#
# Traccia Operativa:
# 1. Variabili da inizializzare: dataset flussi di rete, accumulatori per byte totali, conteggio anomalie e lista per la blacklist.
# 2. Ciclo di iterazione: scorri tutti i record sommando il volume dati a ogni passaggio.
# 3. Isolamento anomalie: se il record riporta un'anomalia, incrementa il conteggio e aggiungi l'IP sorgente alla blacklist se non presente.
# 4. Calcolo metriche: calcola la media di byte scambiati per sessione.
# 5. Output finale: stampa il report riassuntivo completo con tutti i KPI di sicurezza.

traffico_rete = [
    ("192.168.1.10", "HTTPS", 4500, False),
    ("10.0.0.5",     "DNS",    512,  False),
    ("172.16.0.88",  "FTP",   12800, True),
    ("192.168.1.20", "HTTPS", 3200, False),
    ("172.16.0.88",  "SSH",    9600, True),
    ("10.0.0.12",    "HTTP",   1450, False),
    ("192.168.1.99", "TELNET",  220, True)
]

totale_byte = 0
conteggio_anomalie = 0
ip_da_bloccare = []

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE COMPLETO 👇
# ------------------------------------------------------------
