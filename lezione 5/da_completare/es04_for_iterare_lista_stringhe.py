# ESERCIZIO 4 · Lezione 5 (Iterare Direttamente sugli Elementi di una Lista)
# Obiettivo Didattico:
# In Python non serve usare gli indici per scorrere una lista: si itera DIRETTAMENTE
# sugli elementi con la sintassi: 'for elemento in lista:'.
#
# Scenario SysAdmin:
# Abbiamo una lista di hostname di server nell'infrastruttura ITS.
#
# Traccia Operativa:
# 1. Dati di partenza: lista contenente gli hostname dei server da analizzare.
# 2. Ciclo di iterazione: esegui un ciclo for per scorrere direttamente gli elementi della lista senza indici numerici.
# 3. Elaborazione nel ciclo: per ciascun server, ricava il nome formattato tutto in maiuscolo e calcolane la lunghezza.
# 4. Output del report: stampa la riga di verifica formattata per ogni host.

# 1. Data la lista 'servers', usa un ciclo for per scorrere ogni singolo server.
# 2. Per ogni server stampa:
#    - Il nome convertito in maiuscolo (.upper())
#    - Il numero di caratteri del nome (len(server))
# 3. Esempio output: 'Verifica Server: SRV-DATABASE (lunghezza: 12)'

servers = ["srv-web", "srv-database", "srv-auth-ldap", "srv-backup", "srv-proxy"]

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CICLO FOR 👇
# ------------------------------------------------------------
