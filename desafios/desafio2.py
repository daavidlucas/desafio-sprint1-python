segundos_totais = int(input("Digite o tempo total em segundos: "))

horas = segundos_totais // 3600
minutos = (segundos_totais % 3600) // 60
segundos_restantes = segundos_totais % 60

print(f"Tempo formatado: {horas}h {minutos}m {segundos_restantes}s")