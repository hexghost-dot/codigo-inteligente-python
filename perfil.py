class Perfil:
	def __init__(self, nome, idade, cidade):
		self.dados = {
			"nome": nome,
		    "idade": idade, 
			"cidade": cidade
			}
	
	def mostrar_perfil(self):
		for i, (chave, valor) in enumerate(self.dados.items(), start=1):
			print(f"{i}. {chave}: {valor}")

	def atualizar_dado(self, chave, novo_valor):
		if chave not in self.dados:
			self.dados[chave] = novo_valor
			return "Adicionado!"
		else:
			return "Existe uma chave igual."

teste = Perfil(nome="Douglas", idade="100", cidade="Francisco Milto")

while True:
	print("="*100)

	escolha = input("Entrada de dados: ").strip().lower()

	if escolha == "sair":
		break
	elif escolha == "adicionar":
		nome_chave = input("Digite o nome da sua chave: ").strip().lower()
		valor_chave = input("Digite o valor da sua chave: ")
		resultado = teste.atualizar_dado(nome_chave, valor_chave)
		print(resultado)
	elif escolha == "mostrar":
		teste.mostrar_perfil()
	else:
		print("Opção invalida.")
