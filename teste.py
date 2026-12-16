class Calculadora:
    def __init__(self, a : float, b : float):
        self.a = a
        self.b = b

    def somar(self) -> float:
        return self.a + self.b

    def sub(self) -> float:
        return self.a - self.b

    def mult(self) -> float:
        return self.a * self.b

    def div(self) -> float | str:
        try:
            return self.a / self.b
        except ZeroDivisionError:
            return "Não existe divisão por zero." 

def ler_numero(messagem: str) -> float:
    while True:
        try:
            return float(input(messagem).replace(",","."))
        except ValueError:
            return "Entrada invalida. Digite um núneri valido."


number1 = float(input("Digite o primeiro número: "))
number2 = float(input("Digite o segundo número: "))
operacao = input("Escolha uma operação (+, -, *, /): ").strip()

calc = Calculadora(number1, number2)

operacoes = {
    "+": calc.somar,
    "-": calc.sub,
    "*": calc.mult,
    "/": calc.div
}

if operacao in operacoes:
    print("Resultado: ", operacoes[operacao]())
else:
    print("Opção invalida.")