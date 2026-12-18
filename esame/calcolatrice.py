class Calcolatrice:
    def __init__(self):
    # costruttore di Calcolatrice
        self.storico = []
        # è un attributo della classe Calcolatrice che serve
        # a memorizzare i risultati dei calcoli eseguiti.


    # METODI DELLA CLASSE CALCOLATRICE

    # METODI PRIVATI DELLA CLASSE CALCOLATRICE
    # calcola le operazioni aritmetiche di base e memorizza il risultato nello storico
    # gestisce le eccezioni per divisione per zero e tipi di dati non validi
    def _calcola(self, a, b, op):
        try:    
            if op == "+":
                risultato = a + b
            elif op == "-":
                risultato = a - b
            elif op == "*":
                risultato = a * b
            elif op == "/":
                risultato = a / b
            elif op == "%":
                risultato = a % b
            elif op == "^":
                risultato = a ** b
            else:
                return "Operazione non valida"
        except ZeroDivisionError:
            risultato = "Errore: Divisione per zero"
        except TypeError:
            risultato = "Errore: valore non valido"
        except Exception as e:
            risultato = f"Errore: {str(e)}"

        self.storico.append(risultato)
        return risultato


    # METODI PUBBLICI DELLA CLASSE CALCOLATRICE
    def somma(self, a, b): return self._calcola(a, b, "+")
    def differenza(self, a, b): return self._calcola(a, b, "-")
    def moltiplicazione(self, a, b): return self._calcola(a, b, "*")
    def divisione(self, a, b): return self._calcola(a, b, "/")
    def resto(self, a, b): return self._calcola(a, b, "%")
    def potenza(self, a, b): return self._calcola(a, b, "^")

    
    def stampa_storico(self):
        print("\n--- Storico dei risultati ---")
        if not self.storico:
            print("Nessun calcolo eseguito.")
        for valore in self.storico:
            print(valore)
