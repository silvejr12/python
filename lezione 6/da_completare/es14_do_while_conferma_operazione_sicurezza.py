# ESERCIZIO 14 · Lezione 6 (Do-While per Azione Critica: Richiesta Conferma s/n)
# Obiettivo Didattico:
# Pattern do-while applicato a operazioni critiche di sistema (es. rimozione di un volume).
# Richiedere una conferma esplicita ('s' per sì, 'n' per no). Qualsiasi altra risposta deve
# costringere il programma a ripetere la domanda.
#
# Traccia Operativa:
# 1. Pattern Do-While: proponi la domanda di conferma all'amministratore garantendo almeno un'esecuzione del prompt.
# 2. Normalizzazione risposta: ripulisci l'input da spazi e convertilo in minuscolo.
# 3. Valutazione e uscita: gestisci la conferma ('s') o l'annullamento ('n') uscendo dal ciclo; in caso di risposta ambigua, ripeti la domanda.

# 1. Usa 'while True:' per chiedere conferma dell'operazione di formattazione.
# 2. Pulisci la stringa con .strip().lower().
# 3. Se la risposta è 's':
#    - Stampa 'Procedura avviata: eliminazione volume in corso...'
#    - Fai 'break'.
# 4. Se la risposta è 'n':
#    - Stampa 'Operazione annullata dall'utente in sicurezza.'
#    - Fai 'break'.
# 5. Se la risposta è diversa: stampa 'Risposta non valida. Inserire solo 's' oppure 'n'.' e continua il loop.

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO PATTERN DO-WHILE DI CONFERMA 👇
# ------------------------------------------------------------
