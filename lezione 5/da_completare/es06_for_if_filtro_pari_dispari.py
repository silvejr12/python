# ESERCIZIO 6 · Lezione 5 (Combinazione for + if: Controllo Parità con Operatore Modulo %)
# Obiettivo Didattico:
# Integrare una struttura decisionale (if-else) all'interno di un ciclo for per eseguire
# azioni diverse a seconda del valore esaminato.
#
# Traccia Operativa:
# 1. Variabili da inizializzare: sequenza dei PID di processo e contatori distinti per i processi pari e dispari.
# 2. Ciclo di iterazione: esamina ciascun PID con un ciclo for.
# 3. Logica condizionale (if/else): verifica la parità del numero per destinarlo al Core CPU 0 oppure al Core CPU 1, aggiornando il contatore.
# 4. Output finale: stampa l'assegnazione di ogni processo e il bilancio complessivo finale per ciascun core.

# 1. Data la lista 'id_processi', scorri ogni PID con un ciclo for.
# 2. All'interno del ciclo verifica se il PID è pari (pid % 2 == 0) o dispari:
#    - Se pari: stampa '[PARI] PID {pid} -> Assegnato a Core CPU 0'
#    - Se dispari: stampa '[DISPARI] PID {pid} -> Assegnato a Core CPU 1'
# 3. Conta separatamente quanti sono i PID pari e quanti i dispari con due contatori.

id_processi = [1024, 1025, 1026, 1027, 1030, 1031, 1032, 1033]

contatore_pari = 0
contatore_dispari = 0

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE 👇
# ------------------------------------------------------------
