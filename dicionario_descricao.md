# Consulta de Chaves em Dicionário

Script simples em Python feito para praticar iteração em dicionários, validação de entrada do usuário e controle de fluxo com loop.

## Como funciona

1. **Listagem das chaves:** usa `enumerate()` para percorrer o dicionário `nomes` e exibir as chaves disponíveis numeradas a partir de 1.
2. **Loop de consulta:** mantém o programa rodando com `while True` até o usuário digitar `sair`.
3. **Tratamento da entrada:** usa `.strip()` para remover espaços em branco acidentais no início ou no fim do texto e `.lower()` para converter tudo em minúsculas, evitando erros por diferença de digitação.
4. **Validação da chave:** verifica com `if chave in nomes` se a chave existe antes de exibir o valor, evitando `KeyError` caso o usuário digite algo inválido.

## Código

```python
nomes = {
    "idade": "100",
    "sexo": "masculino",
    "nome": "Douglas Magalhães",
    "rua": "Fernando Lima"
}

print("-" * 40)
for i, chave in enumerate(nomes, start=1):
    print(f"{i}.Chave: {chave}")
print("-" * 40)

while True:
    chave = input("Digite a chave: ").strip().lower()

    if chave == "sair":
        break

    if chave in nomes:
        print(nomes[chave])
    else:
        print("Não existe essa chave.")
```

## Como rodar

```bash
python3 dicionario.py
```
