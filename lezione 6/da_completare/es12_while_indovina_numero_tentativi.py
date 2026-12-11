# ESERCIZIO 12 · Lezione 6 (Simulatore Ricerca Indeterminata: Indovina Numero Segreto)
# Obiettivo Didattico:
# Un classico esercizio di logica e loop indeterminato: non sappiamo quanti tentativi serviranno.
#
# Traccia Operativa:
# 1. Variabili da inizializzare: valore target segreto da individuare e contatore dei tentativi compiuti.
# 2. Ciclo di ricerca: prosegui l'analisi iterativa confrontando ogni stima con il bersaglio.
# 3. Feedback direzionale: segnala se il target è più alto o più basso rispetto al valore corrente.
# 4. Uscita e output: arresta il ciclo non appena il valore coincide esattamente e riporta il numero di passi impiegati.

# 1. Definisci 'numero_segreto = 73'.
# 2. Con un 'while True' ricevi i tentativi:
#    - Se tentativo < numero_segreto: stampa 'Troppo basso! ↑'
#    - Se tentativo > numero_segreto: stampa 'Troppo alto! ↓'
#    - Se tentativo == numero_segreto: stampa 'Esatto! 🎉' ed esci con 'break'.
# 3. Tieni traccia del numero di tentativi impiegati e stampalo alla fine.

numero_segreto = 73
tentativi_fatti = 0

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CICLO WHILE 👇
# ------------------------------------------------------------
