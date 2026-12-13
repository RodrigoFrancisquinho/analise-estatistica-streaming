import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter

ler_dados = pd.read_excel("dados.xlsx", nrows=61)

coluna_plataformas = ler_dados["Quais as plataformas de streaming que mais utiliza? (Selecione todas as que se aplicam)"].dropna()
todas_plataformas = coluna_plataformas.str.split(',').explode().str.strip()
contagem = todas_plataformas.value_counts()

ordem_canva = ["Netflix", "Disney+", "HBO Max", "Prime Video", "Apple TV", "Sites pirata", "Stremio", "animefire", "Globoplay"]
contagem = contagem.reindex(ordem_canva).fillna(0)

plt.figure(figsize=(10, 6))

bars = plt.bar(contagem.index, contagem.values, color='#3B82F6', width=0.5)

plt.title("Plataformas de streaming populares", fontsize=18, pad=20, color='#555555')
plt.xticks(rotation=45, ha='right', fontsize=12, color='#666666')
plt.yticks(range(0, 55, 5), fontsize=12, color='#666666')

plt.grid(axis='y', linestyle='--', alpha=0.6, color='#A0AEC0')
plt.gca().set_axisbelow(True) 

for bar in bars:
    yval = bar.get_height()
    if yval > 0:
        plt.text(bar.get_x() + bar.get_width()/2, yval + 1, int(yval), ha='center', va='bottom', fontsize=11, color='#4A5568', fontweight='bold')

plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.gca().spines['left'].set_color('#cccccc')
plt.gca().spines['bottom'].set_color('#cccccc')

plt.tight_layout()
plt.show()

ordem_horas = ["Menos de 2 horas", "2-5 horas", "6-10 horas", "11-15 horas", "Mais de 15 horas"]

df_temp = pd.DataFrame({
    'horas_cat': pd.Categorical(ler_dados["Utiliza aproximadamente quantas horas por semana as plataformas de streaming?"].astype(str).str.strip(), categories=ordem_horas, ordered=True),
    'satisfacao': pd.to_numeric(ler_dados["Qual é o seu grau de satisfação GERAL com as plataformas de streaming que utiliza?"], errors='coerce')
}).dropna()

x_numerico = df_temp['horas_cat'].cat.codes
y = df_temp['satisfacao']

plt.figure(figsize=(10, 6))

plt.scatter(df_temp['horas_cat'], y, color='#7C3AED', alpha=0.5, s=150, label='Respostas')

m, b = np.polyfit(x_numerico, y, 1)
r = np.corrcoef(x_numerico, y)[0, 1]

plt.plot(range(len(ordem_horas)), m * np.arange(len(ordem_horas)) + b, color='#EF4444', linestyle='--', linewidth=2.5, label=f'Linha de Tendência (r = {r:.2f})')

plt.legend(fontsize=12, loc='upper left')

plt.title("Correlação: Tempo de Uso vs. Satisfação", fontsize=18, pad=20, color='#555555')
plt.xlabel("Horas por semana", fontsize=12, color='#666666', labelpad=10)
plt.ylabel("Grau de Satisfação (1-10)", fontsize=12, color='#666666', labelpad=10)

plt.yticks(range(1, 11, 1), fontsize=12, color='#666666')
plt.xticks(fontsize=11, color='#666666')

plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.gca().spines['left'].set_color('#cccccc')
plt.gca().spines['bottom'].set_color('#cccccc')

plt.tight_layout()
plt.show()

contagem_conteudo = ler_dados["Que tipo de conteúdo costuma MAIS assistir?"].dropna().astype(str).value_counts()
contagem_conteudo = contagem_conteudo.sort_values(ascending=False)

fig, ax1 = plt.subplots(figsize=(10, 6))

ax1.bar(contagem_conteudo.index, contagem_conteudo.values, color='#3B82F6', width=0.9, edgecolor='white')

for i, v in enumerate(contagem_conteudo.values):
    ax1.text(i, v - (v * 0.1), str(v), color='white', fontweight='bold', ha='center', va='top')

ax1.set_yticks([]) 
ax1.spines['left'].set_visible(False)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)

ax1.tick_params(axis='x', labelsize=12, labelcolor='#555555')
plt.xticks(rotation=0)

percentagem_acumulada = contagem_conteudo.cumsum() / contagem_conteudo.sum() * 100

ax2 = ax1.twinx() 

ax2.plot(contagem_conteudo.index, percentagem_acumulada, color='#EF4444', marker='o', ms=4, linewidth=2.5)

ax2.set_ylim(0, 105)
ax2.yaxis.set_major_formatter(PercentFormatter())
ax2.tick_params(axis='y', colors='#EF4444', labelsize=11)

ax2.spines['top'].set_visible(False)
ax2.spines['left'].set_visible(False)
ax2.spines['bottom'].set_color('#cccccc')
ax2.spines['right'].set_color('#EF4444')

ax2.grid(axis='y', linestyle='-', alpha=0.2, color='gray')

plt.title("Tipos de conteúdo mais assistidos", fontsize=18, pad=20, color='#555555')

plt.tight_layout()
plt.show()

contagem_companhia = ler_dados["Normalmente vê streaming:"].value_counts()

ordem_fatias = ["Sozinho", "Com amigos", "Com familia", "Tanto sozinho como acompanhado"]
contagem_companhia = contagem_companhia.reindex(ordem_fatias).fillna(0)

cores = ['#4285F4', '#EA4335', '#FBBC05', '#34A853']

fig, ax = plt.subplots(figsize=(10, 7))

wedges, texts, autotexts = ax.pie(contagem_companhia,colors=cores,autopct='%1.0f%%',startangle=90,counterclock=False,textprops=dict(color="white", weight="bold", fontsize=12))

for autotext in autotexts:
    autotext.set_bbox(dict(facecolor='#333333', edgecolor='none', pad=4, alpha=0.9))

ax.legend(wedges, ordem_fatias, loc="center left", bbox_to_anchor=(1, 0.5), frameon=True, facecolor='#F2F2F2',edgecolor='none', fontsize=12, handlelength=0.8, handleheight=0.8, borderpad=1.5, labelspacing=1.8)

plt.title("Companhias para assistir\nstreaming", fontsize=20, weight='bold', color='#444444', pad=20)

plt.subplots_adjust(left=0.0, bottom=0.1, right=0.6, top=0.85)

plt.show()

contagem_substituicao = ler_dados["Considera que as plataformas de streaming substituíram o cinema/televisão tradicional para si?"].value_counts()

ordem_fatias = ["Sim completamente", "Em parte", "Não"]
contagem_substituicao = contagem_substituicao.reindex(ordem_fatias).fillna(0)

cores = ['#4285F4', '#EA4335', '#FBBC05']

fig, ax = plt.subplots(figsize=(10, 7))

wedges, texts, autotexts = ax.pie(contagem_substituicao,colors=cores,autopct='%1.0f%%',startangle=90,counterclock=False,textprops=dict(color="white", weight="bold", fontsize=12))

for autotext in autotexts:
    autotext.set_bbox(dict(facecolor='#333333', edgecolor='none', pad=4, alpha=0.9))

ax.legend(wedges, ordem_fatias,loc="center left",bbox_to_anchor=(1, 0.5),frameon=True,facecolor='#F2F2F2',edgecolor='none', fontsize=12,handlelength=0.8,handleheight=0.8,borderpad=1.5,labelspacing=1.8)

plt.title("Plataformas de streaming\nsubstituíram o cinema/televisão", fontsize=20, weight='bold', color='#444444', pad=20)

plt.subplots_adjust(left=0.0, bottom=0.1, right=0.6, top=0.85)

plt.show()