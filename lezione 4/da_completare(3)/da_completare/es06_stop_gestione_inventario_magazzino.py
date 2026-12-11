# ESERCIZIO 6 · Lezione 4 (Casting Numerico Batch, sum(), len() e Modulo % su Liste)
# Collega: Lezione 2 (casting int, operatori // e %) + Lezione 3 e introdurre (.append, sum, len, .sort, [0], [-1])
#
# Scenario Mentale:
# Abbiamo 3 stringhe numeriche grezze inserite da sensori IoT:
# s1 = "140"
# s2 = "85"
# s3 = "215"
#
# Traccia Operativa:
# 1. Crea una lista vuota 'letture = []'.
# 2. Converti ciascuna stringa in intero con int() e aggiungila alla lista con 3 chiamate a .append().
# 3. Calcola:
#    - La somma totale delle letture con sum(letture).
#    - Il numero di campioni con len(letture).
#    - La media intera usando la divisione intera //: media_intera = somma // totale_campioni.
#    - Il resto della divisione con l'operatore modulo %: scarto = somma % totale_campioni.
# 4. Ordina la lista con .sort() per identificare gli estremi senza usare min() o max():
#    - Valore minimo = letture[0]
#    - Valore massimo = letture[-1]
# 5. Verifica con un singolo 'if':
#    - Se lo scarto (%) è zero, stampa "Distribuzione perfetta senza resto!".
#    - Altrimenti, stampa il valore dello scarto rimanente.

s1 = input("Inserisci prima lettura (es. 140): ").strip()
s2 = input("Inserisci seconda lettura (es. 85): ").strip()
s3 = input("Inserisci terza lettura (es. 215): ").strip()

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE PER COMPLETARE L'ESERCIZIO 👇
# ------------------------------------------------------------

