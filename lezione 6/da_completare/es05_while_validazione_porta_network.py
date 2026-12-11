# ESERCIZIO 5 · Lezione 6 (Validazione Range Porta di Rete 1-65535 con while)
# Obiettivo Didattico:
# Validare input all'interno di un intervallo di conformità [1, 65535].
#
# Scenario:
# Configurazione del firewall: l'utente deve inserire una porta TCP valida compresa tra 1 e 65535.
# Il ciclo while deve rifiutare qualsiasi valore fuori range e richiedere l'inserimento.
#
# Traccia Operativa:
# 1. Struttura del ciclo: predisponi un ciclo di validazione continua per verificare il numero di porta inserito.
# 2. Controllo di range: valuta se il valore rientra rigorosamente nell'intervallo consentito (1-65535).
# 3. Uscita condizionale: accetta il valore e interrompi il ciclo solo a conformità verificata, altrimenti notifica l'errore.

# 1. Usa la tecnica 'while True'.
# 2. Valuta se la porta è compresa: 1 <= porta <= 65535.
# 3. Se corretta: stampa 'Regola firewall applicata alla porta {porta}' e fai break.
# 4. Se non valida: stampa 'Porta non valida (deve essere tra 1 e 65535)'.

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE DI VALIDAZIONE 👇
# ------------------------------------------------------------
