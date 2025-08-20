import csv 

teste = open ("dados.csv")
arquivo = csv.DictReader(teste)

for linha in arquivo:
    if linha ['Valor'] <="50000":
        print(linha)