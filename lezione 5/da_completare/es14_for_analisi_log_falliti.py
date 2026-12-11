# ESERCIZIO 14 · Lezione 5 (SysAdmin: Analisi Log e Rilevamento Tentativi Brute Force)
# Obiettivo Didattico:
# Iterare su una lista di tuple strutturate spacchettando le variabili direttamente nel for:
# 'for orario, ip, utente, esito in logs:'
#
# Scenario:
# Abbiamo il registro accessi SSH del server. Dobbiamo individuare quanti tentativi falliti ('FAIL')
# sono stati eseguiti verso l'utenza critica 'root' e da quali indirizzi IP.
#
# Traccia Operativa:
# 1. Variabili da inizializzare: log strutturati in tuple, contatore fallimenti utente 'root' e lista vuota per gli IP sospetti.
# 2. Ciclo di iterazione con unpacking: scorri i log estraendo orario, ip, utente ed esito direttamente nella firma del for.
# 3. Rilevamento minacce: se il tentativo è fallito ed è indirizzato a root, aggiorna il contatore e registra l'IP senza duplicati.
# 4. Output finale: se i fallimenti su root sono 3 o più, dichiara l'allerta di probabile attacco brute force con gli IP coinvolti.

logs = [
    ("14:00:10", "192.168.1.55", "giovanni", "SUCCESS"),
    ("14:01:22", "10.0.0.99",    "root",     "FAIL"),
    ("14:01:25", "10.0.0.99",    "root",     "FAIL"),
    ("14:01:28", "10.0.0.99",    "root",     "FAIL"),
    ("14:02:15", "192.168.1.60", "mario",    "SUCCESS"),
    ("14:03:00", "172.16.0.4",   "root",     "FAIL")
]

tentativi_root_falliti = 0
ip_sospetti = []

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE 👇
# ------------------------------------------------------------
