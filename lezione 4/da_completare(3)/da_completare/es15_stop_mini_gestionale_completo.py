# ESERCIZIO 15 · Lezione 4 (Data Structures: Stack LIFO vs Queue FIFO con Metodi Array)
# Collega: Lezione 2 (.strip, .upper) + Lezione 3 e introdurre ([0], [-1], .remove, .append, .reverse, .clear, in, len)
#
# Scenario Mentale:
# Nelle telecomunicazioni e nei sistemi operativi, le due strutture dati fondamentali sono:
# 1. PILA (Stack - LIFO: Last In, First Out): l'ultimo pacchetto arrivato è il primo ad essere servito.
# 2. CODA (Queue - FIFO: First In, First Out): il primo pacchetto arrivato è il primo ad essere servito.
#
# Entrambe si possono implementare con le sole liste e i loro metodi nativi!
#
# Buffer iniziale di pacchetti in arrivo:
# buffer = ["PACCHETTO_A", "PACCHETTO_B", "PACCHETTO_C", "PACCHETTO_D"]
#
# Traccia Operativa:
# 1. Aggiunta in coda:
#    - Ricevi un nuovo pacchetto in input (es. "pacchetto_e"), sanificalo con .strip().upper(),
#      e inseriscilo in coda al buffer con .append().
#    - Mostra il buffer e la sua dimensione len(buffer).
#
# 2. Simulazione ESTRAZIONE PILA (LIFO):
#    - L'ultimo pacchetto arrivato si trova all'indice [-1].
#    - Salva in 'estratto_lifo' il valore di buffer[-1].
#    - Rimuovilo dal buffer con buffer.remove(estratto_lifo).
#    - Stampa: "📦 Estratto con logica LIFO (Pila): [estratto_lifo]".
#
# 3. Simulazione ESTRAZIONE CODA (FIFO):
#    - Il primo pacchetto arrivato si trova all'indice [0].
#    - Salva in 'estratto_fifo' il valore di buffer[0].
#    - Rimuovilo dal buffer con buffer.remove(estratto_fifo).
#    - Stampa: "🚚 Estratto con logica FIFO (Coda): [estratto_fifo]".
#
# 4. Inversione dell'ordine di trasmissione:
#    - Inverti la priorità dei pacchetti rimasti usando .reverse().
#    - Verifica con 'in' se "PACCHETTO_B" è ancora presente nel buffer.
#
# 5. Flush finale:
#    - Svuota completamente il buffer con .clear().
#    - Stampa il buffer finale e conferma con len() che contiene 0 elementi.

buffer = ["PACCHETTO_A", "PACCHETTO_B", "PACCHETTO_C", "PACCHETTO_D"]
print(f"Buffer iniziale ({len(buffer)} pacchetti): {buffer}")

nuovo_input = input("Nuovo pacchetto in arrivo (es. PACCHETTO_E): ")

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE PER COMPLETARE L'ESERCIZIO 👇
# ------------------------------------------------------------

