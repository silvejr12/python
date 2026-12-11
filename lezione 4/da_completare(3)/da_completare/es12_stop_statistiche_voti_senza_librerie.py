# ESERCIZIO 12 · Lezione 4 (Calcolo Mediana & Taglio Slicing senza Librerie)
# Collega: Lezione 2 (divisione intera //, modulo %, if/else) + Lezione 3 e introdurre (.sort, len, slicing [1:-1], sum)
#
# Scenario Mentale:
# In statistica e monitoraggio reti, la MEDIANA è più affidabile della media semplice
# perché non viene alterata da valori anomali estremi (outliers).
#
# Algoritmo Mediana (SENZA loop):
# 1. Ordina la lista con .sort().
# 2. Trova l'indice mediano con la divisione intera: mid = len(lista) // 2.
# 3. Se la lunghezza è DISPARI (len % 2 != 0): la mediana è lista[mid].
# 4. Se la lunghezza è PARI (len % 2 == 0): la mediana è la media dei due valori centrali:
#    (lista[mid - 1] + lista[mid]) / 2.
#
# Traccia Operativa:
# 1. Data la lista di misurazioni di latenza:
#    latenze = [45.0, 12.0, 88.0, 34.0, 19.0, 62.0]
# 2. Ordina la lista con .sort().
# 3. Calcola la mediana applicando la formula con un if / else.
# 4. Estrai il "cuore centrale" dei dati escludendo il valore minimo [0] e massimo [-1]
#    usando lo slicing: cuore = latenze[1:-1].
# 5. Calcola la media pulita del cuore dei dati: sum(cuore) / len(cuore).
# 6. Stampa i risultati calcolati.

latenze = [45.0, 12.0, 88.0, 34.0, 19.0, 62.0]
print(f"Latenze disordinate: {latenze}")

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE PER COMPLETARE L'ESERCIZIO 👇
# ------------------------------------------------------------

