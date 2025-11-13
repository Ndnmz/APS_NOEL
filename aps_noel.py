import random
import datetime
import time
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

def gerar_datas_aleatorias(qtd):
    datas = []
    for _ in range(qtd):
        ano = random.randint(2020, 2025)
        mes = random.randint(1, 12)
        dia = random.randint(1, 28)
        hora = random.randint(0, 23)
        minuto = random.randint(0, 59)
        segundo = random.randint(0, 59)
        datas.append(f"{ano}-{mes:02d}-{dia:02d} {hora:02d}:{minuto:02d}:{segundo:02d}")
    return datas

def gerar_datas_ordenadas(qtd):
    """Gera datas ordenadas para o melhor caso do Bubble Sort"""
    datas = []
    data_base = datetime.datetime(2020, 1, 1)
    for i in range(qtd):
        data = data_base + datetime.timedelta(days=i)
        datas.append(data.strftime("%Y-%m-%d %H:%M:%S"))
    return datas

def gerar_datas_reversas(qtd):
    """Gera datas em ordem reversa para o pior caso do Bubble Sort"""
    datas = []
    data_base = datetime.datetime(2025, 12, 31)
    for i in range(qtd):
        data = data_base - datetime.timedelta(days=i)
        datas.append(data.strftime("%Y-%m-%d %H:%M:%S"))
    return datas

def comparar_datas(data1, data2):
    d1 = datetime.datetime.strptime(data1, "%Y-%m-%d %H:%M:%S")
    d2 = datetime.datetime.strptime(data2, "%Y-%m-%d %H:%M:%S")
    return d1 < d2

def bubble_sort(lista):
    n = len(lista)
    for i in range(n):
        trocou = False
        for j in range(0, n - i - 1):
            if not comparar_datas(lista[j], lista[j + 1]):
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                trocou = True
        if not trocou:
            break
    return lista


def merge_sort(lista):
    if len(lista) <= 1:
        return lista
    meio = len(lista) // 2
    esquerda = merge_sort(lista[:meio])
    direita = merge_sort(lista[meio:])
    return merge(esquerda, direita)

def merge(esquerda, direita):
    resultado = []
    i = j = 0
    while i < len(esquerda) and j < len(direita):
        if comparar_datas(esquerda[i], direita[j]):
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1
    resultado += esquerda[i:]
    resultado += direita[j:]
    return resultado

def quick_sort(lista):
    if len(lista) <= 1:
        return lista
    pivo = lista[len(lista) // 2]
    menores = [x for x in lista if comparar_datas(x, pivo)]
    iguais = [x for x in lista if x == pivo]
    maiores = [x for x in lista if not comparar_datas(x, pivo) and x != pivo]
    return quick_sort(menores) + iguais + quick_sort(maiores)

def medir_tempo(func, lista):
    tempos = []
    for _ in range(3): 
        copia = lista.copy()
        inicio = time.perf_counter() #alguma cois performance 
        func(copia)
        fim = time.perf_counter()
        tempos.append(fim - inicio)
    return sum(tempos) / len(tempos)

# Funções para ajuste de curvas
def linear(x, a, b):
    return a * x + b

def nlogn(x, a, b):
    return a * x * np.log(x) + b

def quadratic(x, a, b, c):
    return a * x**2 + b*x + c
    
# Gerar dados para os tamanhos especificados
tamanhos =  [1000, 2000, 3000, 4000, 5000] #[100, 150, 200, 250 , 300]
resultados_medio = {"Bubble Sort": [], "Merge Sort": [], "Quick Sort": []}
resultados_melhor = {"Bubble Sort": [], "Merge Sort": [], "Quick Sort": []}
resultados_pior = {"Bubble Sort": [], "Merge Sort": [], "Quick Sort": []}

print("Gerando dados de teste (isso pode demorar vários minutos)...")

for n in tamanhos:
    print(f"Testando com {n} elementos...")
    
    # Caso médio - dados aleatórios
    dados_aleatorios = gerar_datas_aleatorias(n)
    
    # Caso melhor - dados ordenados (apenas para Bubble Sort)
    dados_ordenados = gerar_datas_ordenadas(n)
    
    # Caso pior - dados em ordem reversa (apenas para Bubble Sort)
    dados_reversos = gerar_datas_reversas(n)
    
    # Medir tempos para caso médio
    resultados_medio["Bubble Sort"].append(medir_tempo(bubble_sort, dados_aleatorios.copy()))
    resultados_medio["Merge Sort"].append(medir_tempo(merge_sort, dados_aleatorios.copy()))
    resultados_medio["Quick Sort"].append(medir_tempo(quick_sort, dados_aleatorios.copy()))
    
    # Medir tempos para melhor caso (apenas Bubble Sort)
    resultados_melhor["Bubble Sort"].append(medir_tempo(bubble_sort, dados_ordenados.copy()))
    resultados_melhor["Merge Sort"].append(medir_tempo(merge_sort, dados_ordenados.copy()))  # Para Merge Sort, melhor caso também é O(n log n)
    resultados_melhor["Quick Sort"].append(medir_tempo(quick_sort, dados_ordenados.copy()))  # Para Quick Sort, melhor caso é O(n log n)
    
    # Medir tempos para pior caso (apenas Bubble Sort)
    resultados_pior["Bubble Sort"].append(medir_tempo(bubble_sort, dados_reversos.copy()))
    resultados_pior["Merge Sort"].append(medir_tempo(merge_sort, dados_reversos.copy()))  # Para Merge Sort, pior caso também é O(n log n)
    resultados_pior["Quick Sort"].append(medir_tempo(quick_sort, dados_reversos.copy()))  # Para Quick Sort, pior caso é O(n²)

# Criar gráficos individuais para cada algoritmo (melhor, médio e pior caso)
algoritmos = ["Bubble Sort", "Merge Sort", "Quick Sort"]
cores = {'melhor': 'green', 'medio': 'blue', 'pior': 'red'}

for algoritmo in algoritmos:
    # Gráfico para MELHOR CASO
    plt.figure(figsize=(10, 6))
    
    tempos = resultados_melhor[algoritmo]
    plt.semilogy(tamanhos, tempos, 'o-', color=cores['melhor'], linewidth=2, markersize=8, label='Tempo real medido')
    
    # Ajustar curva teórica para melhor caso
    x_data = np.array(tamanhos)
    y_data = np.array(tempos)
    x_fit = np.linspace(min(tamanhos), max(tamanhos), 100)
    
    if algoritmo == "Bubble Sort":
        # Bubble Sort: Melhor caso O(n)
        try:
            popt, _ = curve_fit(linear, x_data, y_data, bounds=(0, np.inf))
            y_teorico = linear(x_fit, *popt)
            plt.semilogy(x_fit, y_teorico, '--', color='black', linewidth=2, 
                        label=f'Curva teórica O(n) (C={popt[0]:.1e})')
        except Exception as e:
            print(f"Não foi possível ajustar curva linear para {algoritmo} (melhor caso): {e}")
    
    elif algoritmo == "Merge Sort":
        # Merge Sort: Melhor caso O(n log n)
        try:
            popt, _ = curve_fit(nlogn, x_data, y_data)
            y_teorico = nlogn(x_fit, *popt)
            plt.semilogy(x_fit, y_teorico, '--', color='black', linewidth=2, 
                        label=f'Curva teórica O(n log n) (C={popt[0]:.1e})')
        except Exception as e:
            print(f"Não foi possível ajustar curva n log n para {algoritmo} (melhor caso): {e}")
    
    elif algoritmo == "Quick Sort":
        # Quick Sort: Melhor caso O(n log n)
        try:
            popt, _ = curve_fit(nlogn, x_data, y_data)
            y_teorico = nlogn(x_fit, *popt)
            plt.semilogy(x_fit, y_teorico, '--', color='black', linewidth=2, 
                        label=f'Curva teórica O(n log n) (C={popt[0]:.1e})')
        except Exception as e:
            print(f"Não foi possível ajustar curva n log n para {algoritmo} (melhor caso): {e}")
    
    plt.title(f"{algoritmo} - Melhor Caso", fontsize=14)
    plt.xlabel("Quantidade de dados (n)", fontsize=12)
    plt.ylabel("Tempo (s) - Escala Log", fontsize=12)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(tamanhos)
    plt.tight_layout()
    plt.savefig(f"{algoritmo.replace(' ', '_')}_melhor_caso.png", dpi=300)
    plt.show()
    
    # Gráfico para CASO MÉDIO
    plt.figure(figsize=(10, 6))
    
    tempos = resultados_medio[algoritmo]
    plt.semilogy(tamanhos, tempos, 'o-', color=cores['medio'], linewidth=2, markersize=8, label='Tempo real medido')
    
    # Ajustar curva teórica para caso médio
    x_data = np.array(tamanhos)
    y_data = np.array(tempos)
    x_fit = np.linspace(min(tamanhos), max(tamanhos), 100)
    
    if algoritmo == "Bubble Sort":
        # Bubble Sort: Caso médio O(n²)
        try:
            popt, _ = curve_fit(quadratic, x_data, y_data, bounds=(0, np.inf))
            y_teorico = quadratic(x_fit, *popt)
            plt.semilogy(x_fit, y_teorico, '--', color='black', linewidth=2, 
                        label=f'Curva teórica O(n²) (C={popt[0]:.1e})')
        except Exception as e:
            print(f"Não foi possível ajustar curva quadrática para {algoritmo} (caso médio): {e}")
    
    elif algoritmo == "Merge Sort":
        # Merge Sort: Caso médio O(n log n)
        try:
            popt, _ = curve_fit(nlogn, x_data, y_data)
            y_teorico = nlogn(x_fit, *popt)
            plt.semilogy(x_fit, y_teorico, '--', color='black', linewidth=2, 
                        label=f'Curva teórica O(n log n) (C={popt[0]:.1e})')
        except Exception as e:
            print(f"Não foi possível ajustar curva n log n para {algoritmo} (caso médio): {e}")
    
    elif algoritmo == "Quick Sort":
        # Quick Sort: Caso médio O(n log n)
        try:
            popt, _ = curve_fit(nlogn, x_data, y_data)
            y_teorico = nlogn(x_fit, *popt)
            plt.semilogy(x_fit, y_teorico, '--', color='black', linewidth=2, 
                        label=f'Curva teórica O(n log n) (C={popt[0]:.1e})')
        except Exception as e:
            print(f"Não foi possível ajustar curva n log n para {algoritmo} (caso médio): {e}")
    
    plt.title(f"{algoritmo} - Caso Médio", fontsize=14)
    plt.xlabel("Quantidade de dados (n)", fontsize=12)
    plt.ylabel("Tempo (s) - Escala Log", fontsize=12)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(tamanhos)
    plt.tight_layout()
    plt.savefig(f"{algoritmo.replace(' ', '_')}_caso_medio.png", dpi=300)
    plt.show()
    
    # Gráfico para PIOR CASO
    plt.figure(figsize=(10, 6))
    
    tempos = resultados_pior[algoritmo]
    plt.semilogy(tamanhos, tempos, 'o-', color=cores['pior'], linewidth=2, markersize=8, label='Tempo real medido')
    
    # Ajustar curva teórica para pior caso
    x_data = np.array(tamanhos)
    y_data = np.array(tempos)
    x_fit = np.linspace(min(tamanhos), max(tamanhos), 100)
    
    if algoritmo == "Bubble Sort":
        # Bubble Sort: Pior caso O(n²)
        try:
            popt, _ = curve_fit(quadratic, x_data, y_data)
            y_teorico = quadratic(x_fit, *popt)
            print(*popt)
            plt.semilogy(x_fit, y_teorico, '--', color='black', linewidth=2, 
                        label=f'Curva teórica O(n²) (C={popt[0]:.1e})')
        except Exception as e:
            print(f"Não foi possível ajustar curva quadrática para {algoritmo} (pior caso): {e}")
    
    elif algoritmo == "Merge Sort":
        # Merge Sort: Pior caso O(n log n)
        try:
            popt, _ = curve_fit(nlogn, x_data, y_data)
            y_teorico = nlogn(x_fit, *popt)
            plt.semilogy(x_fit, y_teorico, '--', color='black', linewidth=2, 
                        label=f'Curva teórica O(n log n) (C={popt[0]:.1e})')
        except Exception as e:
            print(f"Não foi possível ajustar curva n log n para {algoritmo} (pior caso): {e}")
    
    elif algoritmo == "Quick Sort":
        # Quick Sort: Pior caso O(n²)
        try:
            popt, _ = curve_fit(quadratic, x_data, y_data)
            y_teorico = quadratic(x_fit, *popt)
            plt.semilogy(x_fit, y_teorico, '--', color='black', linewidth=2, 
                        label=f'Curva teórica O(n²) (C={popt[0]:.1e})')
        except Exception as e:
            print(f"Não foi possível ajustar curva quadrática para {algoritmo} (pior caso): {e}")
    
    plt.title(f"{algoritmo} - Pior Caso", fontsize=14)
    plt.xlabel("Quantidade de dados (n)", fontsize=12)
    plt.ylabel("Tempo (s) - Escala Log", fontsize=12)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(tamanhos)
    plt.tight_layout()
    plt.savefig(f"{algoritmo.replace(' ', '_')}_pior_caso.png", dpi=300)
    plt.show()

print("Gráficos salvos como:")
for algoritmo in algoritmos:
    print(f"- {algoritmo.replace(' ', '_')}_melhor_caso.png")
    print(f"- {algoritmo.replace(' ', '_')}_caso_medio.png")
    print(f"- {algoritmo.replace(' ', '_')}_pior_caso.png")

# Análise dos resultados
print("\n--- Análise dos Resultados ---")
print("Complexidade teórica de cada algoritmo:")
print("- Bubble Sort: Melhor caso O(n), Caso médio O(n²), Pior caso O(n²)") 
print("- Merge Sort: Melhor/Pior/Caso médio O(n log n)")
print("- Quick Sort: Melhor caso O(n log n), Caso médio O(n log n), Pior caso O(n²)")

print("\nTempos para 5.000 elementos (Caso Médio):")
for algoritmo in algoritmos:
    print(f"- {algoritmo}: {resultados_medio[algoritmo][-1]:.4f}s")