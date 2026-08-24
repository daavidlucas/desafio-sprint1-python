preco_original = float(input("Digite o preço original do produto (R$): "))
percentual_desconto = float(input("Digite o percentual de desconto (%): "))

desconto = preco_original * (percentual_desconto / 100)
preco_final = preco_original - desconto

print(f"Desconto: R$ {desconto:.2f}")
print(f"Preço final com desconto: R$ {preco_final:.2f}")