# ESERCIZIO 11 · Lezione 4 (Tuple Immutabili, Unpacking e Conversione Dinamica list/tuple)
# Collega: Lezione 2 (type, assegnazione multipla) + Lezione 3 e introdurre (tuple (), list(), tuple(), lista[i]=..., .append, len)
#
# Concetti Chiave da introdurre.pdf:
# - Le tuple si creano con parentesi tonde () e sono IMMUTABILI (non si possono modificare, aggiungere o togliere elementi).
# - Se provi a fare tupla[0] = valore, Python solleva TypeError!
# - Per modificare una tupla, si usa il pattern: tupla -> list() -> modifica -> tuple().
#
# Traccia Operativa:
# 1. Unpacking della Tupla Iniziale:
#    - Data la tupla immutabile di un socket di rete:
#      socket_info = ("192.168.1.10", 443, "HTTPS")
#    - Esegui l'unpacking in 3 variabili:
#      ip, porta, protocollo = socket_info
#    - Stampa type(socket_info) e i 3 valori estratti.
#
# 2. Conversione e Modifica per Indice:
#    - Converti la tupla in lista modificabile usando list():
#      socket_list = list(socket_info)
#    - Modifica la porta sul posto (sostituisci 443 con 8443) usando l'assegnazione per indice:
#      socket_list[1] = 8443
#    - Aggiungi un quarto elemento con .append("STATO_ATTIVO").
#
# 3. Riconversione in Tupla Immutabile:
#    - Riconverti 'socket_list' in una nuova tupla immutabile usando tuple():
#      nuovo_socket = tuple(socket_list)
#
# 4. Stampa il confronto tra la tupla originale e la nuova tupla aggiornata.

socket_info = ("192.168.1.10", 443, "HTTPS")

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE PER COMPLETARE L'ESERCIZIO 👇
# ------------------------------------------------------------

