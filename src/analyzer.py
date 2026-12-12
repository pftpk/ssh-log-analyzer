with open("samples/auth_sample.log", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        print(linha.strip())