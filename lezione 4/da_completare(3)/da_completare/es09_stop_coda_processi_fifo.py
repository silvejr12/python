# ESERCIZIO 9 · Lezione 4 (Threat Hunting: Intersezione Sonde, Deduplicazione e .sort)
# Collega: Lezione 2 (operatori logici and, or, in) + Lezione 3 e introdurre (concatenazione +, .count, .remove, .sort, len)
#
# Scenario Mentale:
# Due sonde firewall indipendenti (Sonda A e Sonda B) hanno intercettato IP sospetti:
# sonda_a = ["10.0.0.1", "192.168.1.100", "172.16.0.5", "10.0.0.2"]
# sonda_b = ["192.168.1.100", "10.0.0.3", "10.0.0.1", "172.16.0.99"]
#
# Traccia Operativa:
# 1. Verifica Intersezione Critica (Logica 'and' da Lezione 2 + 'in' da Lezione 3):
#    - Verifica se l'IP target "192.168.1.100" è stato visto da ENTRAMBE le sonde:
#      visto_da_entrambe = ("192.168.1.100" in sonda_a) and ("192.168.1.100" in sonda_b)
#
# 2. Unione delle Sonde:
#    - Crea la lista combinata unendo le due liste con l'operatore +:
#      tutti_ip = sonda_a + sonda_b
#    - Mostra il totale IP aggregati con len(tutti_ip).
#
# 3. Analisi e Pulizia Duplicati (.count e .remove da introdurre.pdf):
#    - Conta quante volte compare "10.0.0.1" usando .count("10.0.0.1").
#    - Se compare più di 1 volta: rimuovi il duplicato con .remove("10.0.0.1").
#    - Fai lo stesso per "192.168.1.100": controlla se count > 1 e rimuovi una copia con .remove().
#
# 4. Ordinamento:
#    - Ordina alfabeticamente la lista pulita con .sort().
#    - Estrai il primo IP [0] e l'ultimo IP [-1].
#
# 5. Stampa il report definitivo della blacklist consolidata.

sonda_a = ["10.0.0.1", "192.168.1.100", "172.16.0.5", "10.0.0.2"]
sonda_b = ["192.168.1.100", "10.0.0.3", "10.0.0.1", "172.16.0.99"]

# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE PER COMPLETARE L'ESERCIZIO 👇
# ------------------------------------------------------------

