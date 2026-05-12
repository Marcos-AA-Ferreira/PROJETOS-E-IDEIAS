import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Dados de exemplo
x = np.array([20, 50, 80])
y = np.array([23.552, 54.102, 83.862])

# Cálculo da linha de tendência (regressão linear)
slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)
line = slope * x + intercept

# Pontos de interesse (20, 50 e 80 mL)
x_points = np.array([20, 50, 80])
y_points = slope * x_points + intercept

# Criar gráfico
plt.figure(figsize=(8, 6))
plt.plot(x, y, 'bo', label='Dados obtidos')  # Pontos de dados
plt.plot(x, line, 'r-', label='Linha de Tendência')  # Linha de tendência

# Adicionar marcadores nos pontos de interesse e incluí-los na legenda
plt.scatter(x_points, y_points, color='green', zorder=5, label='Pontos de Interesse')

# Adicionar marcadores nos pontos de interesse
plt.scatter(x_points, y_points, color='green', zorder=5)
for i, txt in enumerate(y_points):
    plt.annotate(f'({x_points[i]} mL, {txt:.2f})', (x_points[i], y_points[i]), textcoords="offset points", xytext=(0,10), ha='center')

# Adicionar a equação da reta e o coeficiente angular no gráfico
equation_text = f'Equação: y = {slope:.2f}x + {intercept:.2f}\nCoeficiente Angular (a): {slope:.2f}'
plt.text(0.05, 0.85, equation_text, transform=plt.gca().transAxes, fontsize=12, color='black', bbox=dict(facecolor='white', alpha=0.5))


# Configurações adicionais do gráfico
plt.xlabel('Volume (mL)')
plt.ylabel('Massa (g)')
plt.title('Gráfico com Linha de Tendência (ÁGUA)')
plt.legend(loc='best')

# Mostrar gráfico
plt.grid(True)
plt.show()