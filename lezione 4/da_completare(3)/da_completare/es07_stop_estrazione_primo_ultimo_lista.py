# ESERCIZIO 7 · Lezione 4 (Sanificazione Token con .replace, .count e .remove di SOLO la Prima Occorrenza)
# Collega: Lezione 2 (.replace, .upper, not) + Lezione 3 e introdurre (.count, .remove, in, len)
#
# Scenario Mentale:
# In una lista di log di rete, compaiono token di errore da mascherare e filtrare:
# log_eventi = ["OK", "WARN_IP", "ERR_DROP", "WARN_IP", "ERR_DROP", "OK", "ERR_DROP"]
#
# Regola Fondamentale da introdurre.pdf:
# Il metodo lista.remove(valore) rimuove SOLO LA PRIMA occorrenza! Le altre rimangono intatte.
#
# Traccia Operativa:
# 1. Conta quante volte compare l'errore critico "ERR_DROP" usando .count("ERR_DROP").
# 2. Rimuovi la prima occorrenza di "ERR_DROP" con .remove("ERR_DROP").
# 3. Verifica con l'operatore 'in':
#    - "ERR_DROP" è ANCORA presente nella lista? Salva il booleano in 'ancora_presente'.
#    - Quante volte compare adesso? Calcola con .count("ERR_DROP") e salvalo in 'nuovo_conteggio'.
# 4. Prendi l'evento alla posizione 1 ('log_eventi[1]') e sostituisci la parola "WARN" con "ALERT"
#    usando il metodo delle stringhe .replace("WARN", "ALERT").
#    Riassegna il valore modificato direttamente sul posto: log_eventi[1] = ...
# 5. Stampa la lista risultante e la sua lunghezza finale len(log_eventi).

log_eventi = ["OK", "WARN_IP", "ERR_DROP", "WARN_IP", "ERR_DROP", "OK", "ERR_DROP"]
print(f"Log iniziale ({len(log_eventi)} eventi): {log_eventi}")

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE PER COMPLETARE L'ESERCIZIO 👇
# ------------------------------------------------------------

