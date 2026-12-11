# ESERCIZIO 9 · Lezione 5 (Stringhe come Sequenze: Scansione Caratteri e Validazione Password)
# Obiettivo Didattico:
# Ricorda che anche le stringhe sono sequenze! Un ciclo 'for c in stringa:' scorre carattere per carattere.
#
# Scenario Cyber Security:
# Validazione della robustezza di una password: contare quanti caratteri sono cifre numeriche,
# quante lettere maiuscole e quante minuscole.
#
# Traccia Operativa:
# 1. Variabili da inizializzare: stringa della password e contatori distinti per cifre, maiuscole, minuscole e caratteri speciali.
# 2. Ciclo di iterazione: esegui un ciclo for per analizzare la stringa carattere per carattere.
# 3. Classificazione caratteri (if/elif/else): per ciascun carattere identifica la categoria e incrementa il relativo contatore.
# 4. Output finale: stampa il report completo sulla composizione e robustezza della password.

password_test = "SecUr1ty_P@ssw0rd_2026!"

cifre = 0
maiuscole = 0
minuscole = 0
speciali = 0
# ------------------------------------------------------------
# 👇 SCRIVI QUI IL TUO CODICE 👇
# ------------------------------------------------------------
from funz import analisi_pw

analisi_pw(password_test)
analisi_pw("cicciopasticio4567")
# for i in password_test:
#     if i.isdigit():
#         cifre+=1
#     elif i.isupper():
#         maiuscole+=1
#     elif i.islower():
#         minuscole+=1
#     else:
#         speciali+=1
# print("password analizzata:",password_test)
# print("cifre:",cifre)
# print("maiuscole:",maiuscole)
# print("minuscole:",minuscole)
# print("caratteri speciali:",speciali)
# if len(password_test) >=12 and cifre > 0 and maiuscole > 0 and minuscole > 0 and speciali > 0:
#     print("esito: Password Robusta")
# else:
#     print("esito: Password debole")