# Criar o projeto localmente
# Crie uma pasta chamada projetos, e dentro dela uma subpasta chamada consumo-energia.
# No arquivo app.py, desenvolva um programa em Python que:
# Peça o nome do aparelho (ex.: “Geladeira”).
# Peça a potência do aparelho em watts (W).
# Peça o tempo médio de uso diário em horas.
# Calcule o consumo mensal em kWh, usando a fórmula:
# consumoMensal = (potencia * horasDia * 30) / 1000

aparelho = input("Qual o nome do aparelho: ")
potencia = float(input("Qual a potencia do aparelho em watts (W): "))
horasDia = float(input("Qual o tempo médio de uso diário em horas: "))

consumoMensal = (potencia * horasDia * 30) / 1000

custoEstimado = consumoMensal * 0.75

print(f"Aparelho: {aparelho}")  
print(f"Consumo Mensal: {consumoMensal}")
print(f"Custo Estimado: {custoEstimado}")