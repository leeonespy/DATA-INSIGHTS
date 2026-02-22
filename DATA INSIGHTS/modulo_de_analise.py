from matplotlib.ticker import FuncFormatter
from datetime import datetime as dt
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np, csv



class AnaliseVendas:
    def __init__(self, ficheiro):
        self.ficheiro = ficheiro        

    def analizar_dados(self, coluna):
        df_csv = pd.read_csv(self.ficheiro, sep=';').head(1000)
        
        n = []
        for dados in df_csv[coluna]:
            n.append(dados)
        return n
    
    def faturamento_total(self):
        faturamento = self.analizar_dados("Preço unitario")
        return sum(faturamento)
    
    def faturamento_medio_dia(self):
        medio_dia = self.faturamento_total() / len(self.analizar_dados("Preço unitario"))
        return medio_dia 
    
    def produto_mais_vendido(self):

        dados = [self.analizar_dados("Produto"), self.analizar_dados("Quantidade")]

        p = []
        q = []
        n = 0
        for i in dados[0]:
            p.append(dados[0][n])
            q.append(dados[1][n])
            n += 1
        
        t = 0
        for f in q:
            if max(q) == q[t]:
                print(f"{p[t]} é o produto mais vendido, {max(q)} unidades em 1 dia.")
            t += 1

    def loja_mais_faturou(self):

        dados = [self.analizar_dados("Loja"), self.analizar_dados("Quantidade"), self.analizar_dados("Preço unitario")]

        l = []
        total = []

        n = 0
        for i in dados[0]:
            l.append(dados[0][n])
            total.append(dados[1][n] * dados[2][n])
            n += 1
        
        t = 0
        for f in total:
            if max(total) == total[t]:
                print(f"A loja que mais vendeu é a loja {l[t]}, com um faturamento total de {max(total)}Kzs")
            t += 1

    def garafico_fat_loja(self):
        dados = [self.analizar_dados("Loja"), self.analizar_dados("Quantidade"), self.analizar_dados("Preço unitario")]

        l = []
        total = []
        n = 0
        for i in dados[0]:
            l.append(dados[0][n])
            total.append(dados[1][n] * dados[2][n])
            n += 1

        plt.bar(l, total)

        ax = plt.gca()
        ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f'{int(x):,}'.replace(',','.')))
        ax.yaxis.offsetText.set_visible(False)
        
        plt.title("Faturamento por loja(Kzs)", loc='center')
        plt.show()

    def garafico_venda_dia(self):
        dados = [self.analizar_dados("Data"), self.analizar_dados("Quantidade")]

        l = []
        q = []
        n = 0
        for i in dados[0]:
            l.append(dados[0][n])
            q.append(dados[1][n])
            n += 1

        plt.bar(l, q)

        ax = plt.gca()
        ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f'{int(x):,}'.replace(',','.')))
        ax.yaxis.offsetText.set_visible(False)
        
        plt.title("Quntidade de Vendas por dia ", loc='center')
        plt.show()



def main():
    AnaliseVendas("C:/Users/win11/Documents/vendas2.csv").garafico_venda_dia()

if __name__ == "__main__":
    main()
