from calcolatrice import Calcolatrice

calc = Calcolatrice()

operazioni = {
    "+": calc.somma,   
    "-": calc.differenza,
    "*": calc.moltiplicazione,
    "/": calc.divisione,
    "%": calc.resto,
    "^": calc.potenza,
}

while True:
    scelta = input("\nOperazione (+, -, *, /, %, ^) o 'exit' per uscire: ").strip().lower()

    if scelta == "exit":
        break

    if scelta not in operazioni:
        print("Operazione non valida. Riprova.")
        continue

    try:

        a = float(input("Primo numero: "))
        b = float(input("Secondo numero: "))
    except ValueError:
        print("Errore: inserisci numeri validi.")
        continue
    
    risultato = operazioni[scelta](a, b)
    print("Risultato:", risultato)
calc.stampa_storico()


