# ESERCIZIO 17 [BONUS] · Lezione 6 (Parsing JSON e Consumo Coda Incidenti con while)
#
# Obiettivo Didattico:
# Utilizzare il modulo standard 'import json' per decodificare 'allarmi_security.json'
# in una lista di dizionari Python, e consumarla uno ad uno con un ciclo 'while coda:'.
#
# Traccia Operativa:
# 1. Variabili da inizializzare: import modulo json, nome file e lista per collezionare gli incidenti critici.
# 2. Deserializzazione JSON: apri il file e carica l'array di oggetti trasformandolo in una lista di dizionari.
# 3. Consumo coda con while: estrai uno alla volta gli eventi dalla lista finché non si svuota completamente.
# 4. Smistamento per livello: notifica ciascun allarme e registra gli ID degli eventi con severità CRITICAL.
# 5. Output finale: conferma lo svuotamento del buffer e visualizza l'elenco degli incidenti ad alta priorità.

# 1. Importa 'json'.
# 2. Apri 'allarmi_security.json' ed estrai la lista con 'coda_allarmi = json.load(f)'.
# 3. Con un ciclo 'while coda_allarmi:':
#    - Estrai il primo elemento con 'evento = coda_allarmi.pop(0)'
#    - Leggi le chiavi del dizionario: evento["id"], evento["host"], evento["livello"], evento["messaggio"]
#    - Se livello == "CRITICAL", aggiungi l'ID a 'incidenti_critici' e stampa l'allarme
#    - Altrimenti stampa la notifica informativa.
# 4. Al termine stampa quanti eventi critici sono stati riscontrati e conferma che la coda è vuota.

import json

nome_file = "allarmi_security.json"
incidenti_critici = []

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE CON JSON.LOAD E WHILE CODA 👇
# ------------------------------------------------------------
