# ESERCIZIO 10 · Lezione 5 (Algoritmo di Ricerca Lineare con Flag Booleano & break)
# Obiettivo Didattico:
# Capire la logica del 'Flag Booleano' (es. trovato = False) unita all'istruzione 'break'
# per interrompere il loop non appena il bersaglio cercato viene localizzato.
#
# Scenario:
# Controllo se un IP sospetto è presente nella blacklist firewall.
#
# Traccia Operativa:
# 1. Variabili da inizializzare: lista IP in blacklist, IP target da cercare, flag booleano di riscontro e indice di posizione.
# 2. Ciclo di iterazione: scorri gli elementi della lista ricercando la corrispondenza con l'IP target.
# 3. Interruzione immediata (break): non appena trovi l'IP, imposta il flag su True, memorizza la posizione e arresta subito il ciclo.
# 4. Output finale: verifica lo stato del flag ed emetti la notifica appropriata (allarme con indice o conferma autorizzazione).

blacklist = ["10.0.0.15", "192.168.1.100", "172.16.5.44", "192.168.1.250"]
ip_da_verificare = "172.16.5.44"

trovato = False
posizione_trovata = -1
# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE 👇
# ------------------------------------------------------------
for i in blacklist:
    