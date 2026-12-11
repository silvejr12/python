# ESERCIZIO 11 · Lezione 6 (Consumo Coda Processi FIFO con while e .pop(0))
# Obiettivo Didattico:
# Pattern di svuotamento dinamico di una lista: iterare finché la lista non è vuota (while len(coda) > 0).
# A ogni giro si estrae il primo elemento con .pop(0) simulando una coda First-In, First-Out (FIFO).
#
# Scenario:
# Un job scheduler estrae i processi dalla coda ed esegue i task uno alla volta.
#
# Traccia Operativa:
# 1. Dati di partenza: coda contenente la lista dei processi in attesa di esecuzione.
# 2. Ciclo di consumo: continua a iterare finché la collezione contiene elementi (valutata come non vuota).
# 3. Estrazione FIFO: preleva a ogni giro il primo elemento della coda, mostrandone l'esecuzione e i job residui.
# 4. Output finale: al termine, conferma il completo svuotamento del buffer di lavoro.

# 1. Data la lista 'coda_job', esegui un ciclo 'while coda_job:' (in Python una lista non vuota vale True!).
# 2. Estrai il primo job con 'job_corrente = coda_job.pop(0)'.
# 3. Stampa: 'Esecuzione {job_corrente}... Job rimanenti in coda: {len(coda_job)}'
# 4. Al termine del while verifica che la lista sia vuota.

coda_job = ["Job_A_Compilazione", "Job_B_TestUnitari", "Job_C_DeployStaging", "Job_D_NotificaSlack"]

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CICLO WHILE DI CONSUMO CODA 👇
# ------------------------------------------------------------
