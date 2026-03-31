# 💡 Calculadora de Consumo de Energia

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)
![GitHub](https://img.shields.io/badge/GitHub-Repository-black?style=flat-square&logo=github)
![Energy](https://img.shields.io/badge/Energy-Calculator-green?style=flat-square&logo=power)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

## 📋 Sobre o Projeto

**Calculadora de Consumo de Energia** é um programa simples e eficiente desenvolvido em Python que permite calcular o consumo mensal de eletricidade de qualquer aparelho elétrico doméstico, além de fornecer uma estimativa de custo mensal baseado no consumo.

### Objetivo
Ajudar usuários a compreender e monitorar o consumo de energia de seus aparelhos elétricos, permitindo melhor gestão de gastos com eletricidade.

---

## 🔧 Tecnologias Utilizadas

- **Linguagem:** Python 3.8+
- **Tipo:** Script de Console (CLI)
- **Dependências:** Nenhuma (biblioteca padrão)

---

## 📐 Fórmula de Cálculo

O programa utiliza a seguinte fórmula para calcular o consumo mensal em **kWh** (quilowatt-hora):

$$\text{Consumo Mensal (kWh)} = \frac{\text{Potência (W)} \times \text{Horas/Dia} \times 30}{1000}$$

**Onde:**
- **Potência (W):** Potência do aparelho em watts
- **Horas/Dia:** Tempo médio de uso diário em horas
- **30:** Número de dias no mês
- **1000:** Fator de conversão de Wh para kWh

**Custo Estimado:**
$$\text{Custo Estimado (R\$)} = \text{Consumo Mensal (kWh)} \times 0.75$$

> A tarifa de R$ 0.75 por kWh é uma estimativa padrão. O valor real pode variar conforme sua região.

---

## 🚀 Como Executar

### Pré-requisitos
- Python 3.8 ou superior instalado
- Terminal ou Prompt de Comando

### Passos

1. **Baixe o reposiório usando o comando no CMD:**
   ```bash
   git clone "https://github.com/IgorSabadini0/consumo_energia"
   ```

2. **Execute o programa:**
   ```bash
   python app.py
   ```

3. **Forneça as informações solicitadas:**
   - Nome do aparelho (ex: Geladeira, Ar-condicionado)
   - Potência em watts (W) - geralmente encontrada na etiqueta do aparelho
   - Tempo médio de uso diário em horas

4. **Visualize os resultados:**
   - Consumo mensal em kWh
   - Custo estimado mensal em reais

### Exemplo de Execução

```
Qual o nome do aparelho: Geladeira
Qual a potencia do aparelho em watts (W): 150
Qual o tempo médio de uso diário em horas: 8

Aparelho: Geladeira
Consumo Mensal: 36.0 kWh
Custo Estimado: 27.0 R$
```

---

## 💡 Dicas Úteis

- A potência geralmente está impressa na parte traseira ou inferior do aparelho
- Para aparelhos com ciclos (como máquina de lavar), considere uma estimativa realista de uso
- Compare o consumo de diferentes aparelhos para identificar os maiores consumidores de energia
- Reduza o consumo diminuindo o tempo de uso ou optando por aparelhos mais eficientes

---

## 📊 Exemplos de Potências Comuns

| Aparelho          | Potência Aproximada |
| ----------------- | ------------------- |
| Geladeira         | 150-300W            |
| Microondas        | 800-1200W           |
| Chuveiro Elétrico | 3000-5200W          |
| Ar-condicionado   | 900-3500W           |
| Lâmpada LED       | 5-15W               |
| Computador        | 300-500W            |
| Televisão         | 40-100W             |
