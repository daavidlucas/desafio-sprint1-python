valor_compra = float(input("Digite o valor total da compra (R$): "))
valor_pago = float(input("Digite o valor pago pelo cliente (R$): "))

troco = valor_pago - valor_compra

print(f"Troco a ser devolvido: R$ {troco:.2f}")