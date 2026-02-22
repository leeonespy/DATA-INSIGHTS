from modulo_de_analise import AnaliseVendas
from cores import Cores as C



def sistema():
    try:
        print(C.negrito + C.amarelo_claro + "\n                     ====================SISTEMA DE ANALISE====================\n" + C.resetar)
        file = input("  Digite o nome do ficheiro, ou a localização do ficheiro para continuar: ")
        while True:
            
            print(C.amarelo + "\n  1-Ver o faturamento total\n  2-Ver o faturamento medio por dia\n  3-Ver o produto mais vendido\n  4-Ver loja que mais faturou\n  5-Ver a loja que mais faturou em graficos\n  6-Ver o faturamento medio por dia em graficos\n  7-Sair" + C.resetar)
            opcao = int(input("Digite uma das opções acima para continuar: "))

            if opcao == 1:
                print(C.verde_claro + f"O faturamento total é de {AnaliseVendas(file).faturamento_total()}Kzs" + C.resetar)
            elif opcao == 2:
                print(C.verde_claro + f"O faturamento médio é de {AnaliseVendas(file).faturamento_medio_dia()}Kzs" + C.resetar)
            elif opcao == 3:
                AnaliseVendas(file).produto_mais_vendido()
            elif opcao == 4:
                AnaliseVendas(file).loja_mais_faturou()
            elif opcao == 5:
                AnaliseVendas(file).garafico_fat_loja()
            elif opcao == 6:
                AnaliseVendas(file).garafico_venda_dia()
            elif opcao == 7:
                break
            else:
                print(C.vermelho + "Error: Opção invalida!" + C.resetar)


    except(ValueError, TypeError, IndexError, FileNotFoundError, FileExistsError) as e:
        print(C.vermelho + f"Error: {e}!" + C.resetar)


sistema()