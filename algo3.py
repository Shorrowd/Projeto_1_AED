import time
import random
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import pandas as pd
from sklearn.metrics import r2_score

def algo3(x):
    minimo = min(x)
    maximo = max(x)
    soma_esperada = sum(range(minimo, maximo + 1))
    soma_real = sum(x)
    print("Output:", soma_esperada - soma_real)
    return soma_esperada - soma_real
        
tamanhos = [100000, 200000, 500000, 750000, 1000000]

def medir_tempo_execucao(algoritmo, tamanho_lista):
    for i in range(5):  # Executar 5 vezes e calcular média
        tempos = []

        lista = list(range(tamanho_lista))  
        lista.remove(random.randint(int(tamanho_lista/4), 3*int(tamanho_lista/4)))  
        random.shuffle(lista)  

        inicio = time.time()
        algoritmo(lista)
        fim = time.time()
        tempos.append(fim - inicio)

    return sum(tempos) / len(tempos)

tempos = []

for tamanho in tamanhos:
    tempo = medir_tempo_execucao(algo3, tamanho)
    tempos.append(tempo)
    print(f"Tamanho da lista: {tamanho}, Tempo de execução: {tempo:.3f} segundos")

tamanhos_np = np.array(tamanhos)
tempos_np = np.array(tempos)

coef = np.polyfit(tamanhos_np, tempos_np, 1)
y_pred = np.polyval(coef, tamanhos_np)

r2 = r2_score(tempos_np, y_pred)
print(f"Coeficiente de Determinação (R²): {r2:.5f}")

def regressao(data, choice):
    data = pd.DataFrame(data, columns=["Tamanho da Lista (n)", "Tempo de Execução (segundos)"])
    data = data.groupby("Tamanho da Lista (n)", as_index=False)["Tempo de Execução (segundos)"].mean()

    #Regressão adequada para cada Algoritmo
    if choice == 1:
        sns.regplot(data, x="Tamanho da Lista (n)", y="Tempo de Execução (segundos)", order=2)

    elif choice == 2:
        data["log_n"] = data["Tamanho da Lista (n)"] * np.log2(data["Tamanho da Lista (n)"])
        sns.regplot(data, x="log_n", y="Tempo de Execução (segundos)")

    elif choice == 3:
        sns.regplot(data, x="Tamanho da Lista (n)", y="Tempo de Execução (segundos)", order=1)


plt.figure(figsize=(10, 6))
regressao(list(zip(tamanhos_np, tempos_np)), 3)
plt.title("Regressão Linear do Tempo de Execução do Algoritmo Elaborado\nCoeficiente de Determinação (R²): {:.5f}".format(r2))
plt.grid(True)
plt.show()

exit()