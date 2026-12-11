# ESERCIZIO 13 · Lezione 5 (Cyber Security: Analisi Output Port Scanning)
# Obiettivo Didattico:
# Combinazione avanzata di for, tuple di riferimento e classificazione multi-ramo (if-elif-else).
#
# Scenario:
# Uno script riceve la lista di porte TCP aperte su un server e deve evidenziare i rischi:
# - Porte chiare/non crittografate pericolose: 21 (FTP), 23 (Telnet), 80 (HTTP)
# - Porte crittografate standard sicure: 22 (SSH), 443 (HTTPS)
# - Qualsiasi altra porta: considerata porta custom/non standard
#
# Traccia Operativa:
# 1. Variabili da inizializzare: lista delle porte aperte, tuple di riferimento per porte insicure e sicure, contatore allerte.
# 2. Ciclo di iterazione: esamina ciascuna porta con un ciclo for.
# 3. Classificazione multi-ramo (if/elif/else): categorizza la porta in base all'appartenenza alle tuple (insicura, sicura o custom).
# 4. Output finale: stampa lo stato di ciascun servizio e il totale complessivo delle porte esposte a rischio.

# 1. Crea le tuple di riferimento: 'porte_rischiose = (21, 23, 80)' e 'porte_sicure = (22, 443)'.
# 2. Con un ciclo for scorri ogni porta in 'porte_rilevate'.
# 3. Verifica con l'operatore 'in' l'appartenenza a ciascuna tupla:
#    - Se è in porte_rischiose: stampa '🔴 ALLERTA: Porta {porta} aperta in chiaro!'
#    - Elif è in porte_sicure: stampa '🟢 SICURA: Porta {porta} crittografata autorizzata.'
#    - Else: stampa '🟡 CUSTOM: Porta {porta} (richiede audit manuale).'
# 4. Calcola il conteggio totale delle porte a rischio.

porte_rilevate = [21, 22, 23, 80, 443, 3306, 8080, 9999]

porte_rischiose = (21, 23, 80)
porte_sicure = (22, 443)

totale_rischiose = 0

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CICLO FOR E CONTROLLI 👇
# ------------------------------------------------------------
