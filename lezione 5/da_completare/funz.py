def analisi_pw(password):


    cifre = 0
    maiuscole = 0
    minuscole = 0
    speciali = 0

    for i in password:
        if i.isdigit():
            cifre+=1
        elif i.isupper():
            maiuscole+=1
        elif i.islower():
            minuscole+=1
        else:
            speciali+=1
    print("password analizzata:",password)
    print("cifre:",cifre)
    print("maiuscole:",maiuscole)
    print("minuscole:",minuscole)
    print("caratteri speciali:",speciali)
    if len(password) >=12 and cifre > 0 and maiuscole > 0 and minuscole > 0 and speciali > 0:
        print("esito: Password Robusta")
    else:
        print("esito: Password debole")

