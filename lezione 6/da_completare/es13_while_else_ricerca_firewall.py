# ESERCIZIO 13 · Lezione 6 (Il Blocco else del ciclo while: Ricerca Esaurita)
# Obiettivo Didattico:
# Python possiede una caratteristica unica: la clausola 'else' collegata a un ciclo while!
# Il blocco 'else:' viene eseguito SOLO se il ciclo termina normalmente (la condizione diventa False).
# Se il ciclo si interrompe con 'break', il blocco 'else' viene COMPLETAMENTE SALTATO.
#
# Traccia Operativa:
# 1. Variabili da inizializzare: lista degli indirizzi autorizzati in whitelist, IP cercato e indice di scansione.
# 2. Ciclo di ricerca con break: scorri gli elementi e, se trovi l'IP cercato, segnalalo e interrompi subito il ciclo.
# 3. Clausola di fine ricerca (else): associa al while un blocco dedicato che scatti SOLO se la lista si esaurisce senza alcun break.
# 4. Output finale: notifica che l'IP è sconosciuto solo in caso di ricerca infruttuosa.

# 1. Data la lista di IP 'whitelist' e un 'ip_cercato'.
# 2. Usa un indice 'i = 0' e 'while i < len(whitelist):'
# 3. Se whitelist[i] == ip_cercato:
#    - Stampa 'IP autorizzato localizzato alla posizione {i}!'
#    - Interrompi con 'break'.
# 4. Aggiungi il blocco 'else:' al while che stampa:
#    'Nessuna corrispondenza trovata: l'IP non è presente nella whitelist!'

whitelist = ["192.168.1.10", "192.168.1.20", "192.168.1.30"]
ip_cercato = "192.168.1.99"
i = 0

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO WHILE CON CLAUSOLA ELSE 👇
# ------------------------------------------------------------
