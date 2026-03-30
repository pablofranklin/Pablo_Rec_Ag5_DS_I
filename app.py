# --- Calculadora de Consumo de Energia ---
print("⚡ Bem-vindo à Calculadora de Consumo!")
print("-" * 30)

# Entrada de dados
aparelho = input("Qual o nome do aparelho? (ex: Geladeira): ")
potencia = float(input(f"Qual a potência do(a) {aparelho} em Watts (W)? "))
horas_dia = float(input(f"Quantas horas por dia o(a) {aparelho} é usado(a)? "))

# Cálculo do Consumo Mensal (kWh)
# Fórmula: (Potência * Horas * 30 dias) / 1000
consumo_mensal = (potencia * horas_dia * 30) / 1000

# Cálculo de Custo (Baseado em R$ 0,75 por kWh)
custo_mensal = consumo_mensal * 0.75

# Exibição do Resultado
print("-" * 30)
print(f"✅ Aparelho: {aparelho}")
print(f"📊 Consumo estimado: {consumo_mensal:.2f} kWh/mês")
print(f"💰 Custo estimado: R$ {custo_mensal:.2f}")
print("-" * 30)