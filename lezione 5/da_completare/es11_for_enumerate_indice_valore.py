# ESERCIZIO 11 · Lezione 5 (Funzione enumerate(): Indice ed Elemento in Contemporanea)
# Obiettivo Didattico:
# Invece di gestire contatori manuali, Python offre la funzione nativa 'enumerate(sequenza, start=1)'
# che a ogni giro produce una coppia (indice, elemento).
#
# Scenario:
# Generare una checklist ordinata delle operazioni di manutenzione server.
#
# Traccia Operativa:
# 1. Dati di partenza: lista delle attività operative di manutenzione server.
# 2. Ciclo di iterazione con enumerate: scorri la lista ottenendo contestualmente l'indice progressivo (da 1) e il task.
# 3. Controllo priorità: se l'attività contiene parole chiave di rilievo ('SSL' o 'critico'), applica un contrassegno di alta priorità.
# 4. Output finale: stampa la checklist ordinata e formattata con gli eventuali tag di allerta.

# 1. Data la lista 'tasks', usa 'for num, operazione in enumerate(tasks, start=1):'
# 2. All'interno stampa la voce formattata: 'Task #{num:02d}: {operazione}'
# 3. Se l'operazione contiene la parola 'critico' o 'SSL' (usa l'operatore 'in'),
#    aggiungi un tag '[ALTA PRIORITÀ]'.

tasks = [
    "Verifica spazio libero partizioni disco",
    "Rinnovo certificato SSL del portale web",
    "Controllo integrità database (critico)",
    "Pulizia file temporanei /tmp",
    "Backup snapshot VM su storage secondario"
]

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CICLO CON ENUMERATE 👇
# ------------------------------------------------------------
