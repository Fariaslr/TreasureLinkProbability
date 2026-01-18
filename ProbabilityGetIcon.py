import matplotlib.pyplot as plt
from math import comb

# Parâmetros do evento
total_jogadores = 250
epicos = 4
nao_epicos = total_jogadores - epicos
giros = 51

# Cálculo da probabilidade para k épicos
def prob_epicos(k):
    return (comb(epicos, k) * comb(nao_epicos, giros - k)) / comb(total_jogadores, giros)

# Valores de k possíveis
k_values = [0, 1, 2, 3, 4]
probabilidades = [prob_epicos(k) * 100 for k in k_values]

# Gráfico
plt.figure(figsize=(8, 5))
plt.bar(k_values, probabilidades)
plt.xlabel("Number of Epics Obtained")
plt.ylabel("Probability (%)")
plt.title("Probability of Getting Epics with 51 Spins (Treasure Link)")
plt.xticks(k_values)
plt.grid(axis='y', linestyle='--', alpha=0.3)

# Mostrar valores em cima das barras
for i, prob in enumerate(probabilidades):
    plt.text(k_values[i], prob + 0.5, f"{prob:.1f}%", ha='center')

plt.tight_layout()

plt.savefig('icons_probability_line.png', dpi=300)
plt.show()
