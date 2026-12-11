# ESERCIZIO 10 · Lezione 4 (La Trappola dei Float Binari vs Precisione con Decimal e sum())
# Collega: Lezione 2 (float, precisione, type) + introdurre.pdf (import decimal, Decimal, sum, .append, .sort)
#
# Concetto Chiave da introdurre.pdf:
# "float è un tipo nativo basato su frazioni binarie: molti numeri decimali (come 0.1)
# non sono rappresentabili esattamente e possono generare errori di arrotondamento (es. 0.1 + 0.2 = 0.30000000000000004).
# Con Decimal('0.1') invece i calcoli sono matematicamente esatti!"
#
# Traccia Operativa:
# 1. Il Paradosso dei Float:
#    - Crea la lista: float_list = [0.1, 0.1, 0.1]
#    - Calcola la somma con sum(float_list).
#    - Verifica se sum(float_list) == 0.3: salva il booleano in 'float_uguale_a_tre_decimi'.
#    - Stampa la somma dei float e il risultato del confronto.
#
# 2. La Risoluzione con Decimal:
#    - Importa il modulo decimal e la classe Decimal:
#      import decimal
#      from decimal import Decimal
#    - Verifica il type di decimal con type(decimal) e salvalo in 'tipo_modulo'.
#    - Crea la lista con oggetti Decimal:
#      decimal_list = [Decimal("0.1"), Decimal("0.1"), Decimal("0.1")]
#    - Aggiungi un nuovo valore Decimal("0.7") con .append().
#    - Ordina la lista con .sort().
#    - Calcola la somma totale con sum(decimal_list) e salvala in 'somma_decimal'.
#    - Verifica se somma_decimal == Decimal("1.0"): salva in 'decimal_esatto'.
#
# 3. Estrai e stampa:
#    - Il primo elemento [0] e l'ultimo [-1] di decimal_list.
#    - Stampa 'decimal_esatto' a riprova della precisione perfetta.

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE PER COMPLETARE L'ESERCIZIO 👇
# ------------------------------------------------------------

