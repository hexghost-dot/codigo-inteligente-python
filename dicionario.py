nomes = {"idade": "100",
         "sexo": "masculino",
         "nome": "Douglas Magalhães",
         "rua": "Fernando Lima"}

print("-"*40)
for i, chave in enumerate(nomes, start=1):
    print(f"{i}.Chave: {chave}")
print("-"*40)

while True:
    chave = input("Digite a chave: ").strip().lower()

    if chave == "sair" :
        break

    if chave in nomes:
        print(nomes[chave])
    else:
        print("Não existe essa chave.")