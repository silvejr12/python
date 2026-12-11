# ESERCIZIO 6 · Lezione 6 (Autenticazione con Tentativi Massimi & Blocco Account)
# Obiettivo Didattico:
# Gestire un ciclo while con limite massimo di tentativi (contatore di guardia).
#
# Scenario Cyber Security:
# Verifica del PIN di sblocco terminale. L'utente ha al massimo 3 tentativi.
# Se indovina prima, si esce con successo. Se esaurisce i 3 tentativi, l'account viene bloccato.
#
# Traccia Operativa:
# 1. Variabili da inizializzare: credenziale corretta, contatore del budget tentativi ammessi e flag di accesso.
# 2. Ciclo di autenticazione: mantieni il ciclo attivo finché rimangono tentativi e l'accesso non è ancora avvenuto.
# 3. Verifica credenziale: se il dato è esatto, attiva il flag di successo; altrimenti riduci i tentativi e avvisa l'utente.
# 4. Output finale: a fine ciclo emetti la notifica appropriata (accesso autorizzato o blocco definitivo con allarme).

# 1. Imposta 'PIN_CORRETTO = "4589"', 'tentativi_rimasti = 3', 'accesso_eseguito = False'.
# 2. Con un while 'tentativi_rimasti > 0 and not accesso_eseguito':
#    - Ricevi il pin inserito.
#    - Se pin == PIN_CORRETTO: imposta accesso_eseguito = True.
#    - Altrimenti: decrementa tentativi_rimasti e segnala l'errore.
# 3. Al termine del while:
#    - Se accesso_eseguito: stampa '🔓 Accesso Autorizzato al Sistema!'
#    - Altrimenti: stampa '🚨 ACCOUNT BLOCCATO: Superato il limite di 3 tentativi falliti!'

PIN_CORRETTO = "4589"
tentativi_rimasti = 3
accesso_eseguito = False

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CICLO WHILE 👇
# ------------------------------------------------------------
