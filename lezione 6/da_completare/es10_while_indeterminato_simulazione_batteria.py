# ESERCIZIO 10 · Lezione 6 (Simulazione Scarica Batteria Dispositivo IoT)
# Obiettivo Didattico:
# Modellare un processo fisico o sistemistico con iterazioni indeterminate basate su calcoli variabili.
#
# Scenario IoT:
# Un sensore da campo parte con carica al 100%. A ogni ciclo orario consuma una percentuale di batteria
# variabile. Il ciclo deve continuare finché la batteria è >= 15% (soglia critica di allerta).
#
# Traccia Operativa:
# 1. Variabili da inizializzare: percentuale di carica iniziale, soglia critica di allerta e contatore ore trascorse.
# 2. Ciclo di scarica: continua l'attività del dispositivo finché la carica rimane uguale o superiore alla soglia di guardia.
# 3. Calcolo consumi: scala l'assorbimento orario e incrementa il monte ore di servizio.
# 4. Output finale: quando scatta la soglia minima, stampa la notifica di attivazione standby e il totale delle ore garantite.

carica = 100
ore_trascorse = 0
SOGLIA_CRITICA = 15

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CICLO WHILE 👇
# ------------------------------------------------------------
