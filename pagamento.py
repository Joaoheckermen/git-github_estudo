# Importa Decimal para realizar cálculos monetários com precisão e evitar erros de arredondamento com ponto flutuante.
from decimal import Decimal


# Função que calcula o valor final do pagamento, incluindo uma taxa de 10%.
def calcular_total(valor: Decimal) -> Decimal:
	"""Exemplo simples: acrescenta 10% de taxa ao valor do pagamento."""
	# Impede o processamento de valores iguais a zero ou negativos.
	if valor <= 0:
		raise ValueError("O valor deve ser maior que zero.")
	# Multiplica o valor por 1.10 e limita o resultado a duas casas decimais (centavos).
	return (valor * Decimal("1.10")).quantize(Decimal("0.01"))


# Função usada para testar o cálculo com um pagamento de exemplo.
def testar_pagamento() -> None:
	# Define o valor original do pagamento como R$ 100,00.
	valor = Decimal("100.00")
	# Calcula o total aplicando a taxa definida na função.
	total = calcular_total(valor)
	# Confere se o resultado calculado é exatamente R$ 110,00.
	assert total == Decimal("110.00")
	# Exibe uma mensagem de aprovação com o valor final.
	print(f"Pagamento aprovado: R$ {total}")


# Executa o teste automaticamente apenas quando este arquivo é executado diretamente.
if __name__ == "__main__":
	testar_pagamento()

