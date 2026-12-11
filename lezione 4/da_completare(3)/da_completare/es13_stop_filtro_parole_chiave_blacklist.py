# ESERCIZIO 13 · Lezione 4 (Aliasing di Memoria vs Copia Indipendente .copy e Svuotamento .clear)
# Collega: Lezione 2 (operatore == vs is, id) + Lezione 3 e introdurre (.copy, .clear, .append, .reverse)
#
# Uno dei concetti più fraintesi in programmazione:
# Se scrivi: b = a
# NON hai creato una seconda lista! Hai solo creato un secondo nome (alias) che punta alla STESSA lista in memoria!
# Qualsiasi modifica su 'a' si rifletterà anche su 'b'!
# Per creare una vera copia indipendente, DEVI usare: clone = a.copy() oppure clone = a[:]
#
# Traccia Operativa:
# 1. Abbiamo la lista sorgente:
#    a = [10, 20, 30]
# 2. Crea un alias assegnando:
#    alias = a
# 3. Crea una copia indipendente con .copy():
#    clone = a.copy()
# 4. Esegui modifiche sulla lista originale 'a':
#    - Aggiungi il valore 99 con a.append(99).
#    - Inverti la lista originale con a.reverse().
# 5. Verifica cosa contengono 'a', 'alias' e 'clone':
#    - 'alias' si è modificato insieme ad 'a'?
#    - 'clone' è rimasto [10, 20, 30] intatto?
# 6. Svuota completamente la lista originale con a.clear():
#    - Cosa contiene adesso 'alias'? (dovrebbe essere []).
#    - Cosa contiene adesso 'clone'? (dovrebbe essere ancora [10, 20, 30]!).
# 7. Stampa tutte le conferme a video.

a = [10, 20, 30]

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE PER COMPLETARE L'ESERCIZIO 👇
# ------------------------------------------------------------

