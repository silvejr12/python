# ESERCIZIO 7 · Lezione 5 (Monitoraggio Sistemi: Filtro Soglia Critica con for + if)
# Obiettivo Didattico:
# Utilizzare for + if per implementare una logica di 'guardia' / allarme su flussi di metriche.
#
# Scenario:
# Rilevazioni del carico percentuale della CPU registrate ogni minuto.
# Vogliamo identificare tutti i momenti in cui il carico supera la soglia critica dell'80%.
#
# Traccia Operativa:
# 1. Variabili da inizializzare: serie temporale dei carichi CPU, soglia critica d'allarme (80%) e contatore allerte.
# 2. Ciclo di iterazione: esamina una a una le percentuali di carico con un ciclo for.
# 3. Controllo soglia (if): confronta il valore corrente con la soglia; se superata, emetti l'allarme e incrementa il contatore.
# 4. Output finale: al termine della scansione, stampa il totale complessivo degli allarmi generati.

# 1. Definisci 'soglia_critica = 80'.
# 2. Inizializza 'allarmi = 0'.
# 3. Scorri la lista 'letture_cpu'.
# 4. Se la lettura >= soglia_critica:
#    - Stampa: '⚠️ ALLARME: Rilevato picco anomalo di {lettura}%!'
#    - Incrementa il contatore 'allarmi'.
# 5. Fuori dal ciclo stampa il numero complessivo di allarmi rilevati.

letture_cpu = [45, 62, 88, 73, 91, 55, 84, 99, 68, 79, 85]
soglia_critica = 80
allarmi = 0

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE 👇
# ------------------------------------------------------------
