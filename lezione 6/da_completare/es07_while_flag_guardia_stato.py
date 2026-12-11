# ESERCIZIO 7 · Lezione 6 (Gestione Ciclo tramite Flag Booleano di Guardia)
# Obiettivo Didattico:
# Comprendere l'uso di una variabile flag (es. 'sistema_attivo = True') per controllare
# l'esecuzione del ciclo da punti diversi del programma senza abusare di break.
#
# Scenario:
# Demone di monitoraggio del server: esegue controlli periodici.
# Se la memoria RAM libera scende sotto la soglia minima di sicurezza, il flag viene posto a False
# e il loop si arresta ordinatamente.
#
# Traccia Operativa:
# 1. Variabili da inizializzare: flag booleano di stato del sistema e soglia minima di sicurezza per la memoria.
# 2. Ciclo con flag di guardia: governa l'esecuzione del ciclo direttamente tramite il valore della variabile di stato.
# 3. Monitoraggio risorse: a ogni passaggio analizza la RAM; se scende sotto la soglia, commuta il flag per arrestare il demone.
# 4. Output finale: fuori dal ciclo, stampa la conferma di spegnimento controllato e tempestivo.

sistema_in_esecuzione = True
soglia_ram_minima = 200
letture_ram_mb = [850, 620, 410, 180, 90]
step = 0

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CICLO CON FLAG 👇
# ------------------------------------------------------------
