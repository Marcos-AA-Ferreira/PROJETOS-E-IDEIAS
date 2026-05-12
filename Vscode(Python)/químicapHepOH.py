import math
import matplotlib.pyplot as plt
import numpy as np

while True:
    Q=int(input('Qual informação você deseja obter? \n'
                '(1) pH;\n'
                '(2) pOH;\n'
                '(3) [H+](mol/L);\n'
                '(4) [OH-](mol/L);\n'
                '(0) Sair do programa.\n'
                ''))

    if Q==1:
        CH = float(input('Qual é a concentração molar do H+(mol/L): '))
        pH = -(math.log10(CH))
        print(f' O seu pH é de {pH:.2f}')
        EixoX=[]
        EixoY=[]
        for y in np.arange(0.10,CH):
            EixoY.append(y)
            x = -(math.log10(y))
            EixoX.append(x)

        plt.plot(EixoX, EixoY, linewidth=5)
        plt.xlabel('Variação de pH', color='gold')
        plt.ylabel('Variação da concentração de H+', color='silver')
        plt.show()


    elif Q==2:
        COH = float(input('Qual é a concentração molar do OH-(mol/L): '))
        pOH = -(math.log10(COH))
        print(f' O seu pOH é de {pOH:.2f}')
        EixoX = []
        EixoY = []
        for y in np.arange(0.10, COH):
            EixoY.append(y)
            x = -(math.log10(y))
            EixoX.append(x)

        plt.plot(EixoX, EixoY, linewidth=5)
        plt.xlabel('Variação de pOH', color='gold')
        plt.ylabel('Variação da concentração de OH-', color='silver')
        plt.show()

    elif Q==3:
        while True:
            NX=int(input('Você deseja obter essa informação pelo pH ou pOH? \n'
                        '(1) pH;\n'
                        '(2) pOH \n'
                         ''))

            if NX==1:
                pH=float(input('Qual o valor de pH? '))
                CH=10**(-(math.log10(pH)))
                print(f' A sua concentração de H+ é de {CH:.2f} mol/L')
                EixoX = []
                EixoY = []
                for y in np.arange(0.10, pH):
                    EixoY.append(y)
                    x = 10**(-(math.log10(y)))
                    EixoX.append(x)

                plt.plot(EixoX, EixoY, linewidth=5)
                plt.xlabel('Variação da concentração de H+', color='gold')
                plt.ylabel('Variação de pH', color='silver')
                plt.show()
                break

            elif NX==2:
                pOH = float(input('Qual o valor de pOH? '))
                pH=14-pOH
                CH = 10**(-(math.log10(pH)))
                print(f' A sua concentração de H+ é de {CH:.2f} mol/L')
                EixoX = []
                EixoY = []
                for y in np.arange(0.10, pOH):
                    EixoY.append(y)
                    z=14-y
                    x = 10 ** (-(math.log10(z)))
                    EixoX.append(x)

                plt.plot(EixoX, EixoY, linewidth=5)
                plt.xlabel('Variação da concentração de H+', color='gold')
                plt.ylabel('Variação de pOH', color='silver')
                plt.show()
                break

            else:
                print('Opção inválida')

    elif Q==4:
        while True:
            NY = int(input('Você deseja obter essa informação pelo pH ou pOH? \n'
                           '(1) pH;\n'
                           '(2) pOH \n'
                           ''))

            if NY == 1:
                pOH = float(input('Qual o valor de pOH? '))
                COH = 10 ** (-(math.log10(pOH)))
                print(f' A sua concentração de OH- é de {COH:.2f} mol/L')
                EixoX = []
                EixoY = []
                for y in np.arange(0.10, pOH):
                    EixoY.append(y)
                    x = 10 ** (-(math.log10(y)))
                    EixoX.append(x)

                plt.plot(EixoX, EixoY, linewidth=5)
                plt.xlabel('Variação da concentração de OH-', color='gold')
                plt.ylabel('Variação de pOH', color='silver')
                plt.show()
                break

            elif NY == 2:
                pH = float(input('Qual o valor de pH? '))
                pOH = 14 - pH
                COH = 10 ** (-(math.log10(pOH)))
                print(f' A sua concentração de OH- é de {COH:.2f} mol/L')
                EixoX = []
                EixoY = []
                for y in np.arange(0.10, pH):
                    EixoY.append(y)
                    z = 14 - y
                    x = 10 ** (-(math.log10(z)))
                    EixoX.append(x)

                plt.plot(EixoX, EixoY, linewidth=5)
                plt.xlabel('Variação da concentração de OH-', color='gold')
                plt.ylabel('Variação de pH', color='silver')
                plt.show()
                break

            else:
                print('Opção inválida')

    elif Q==0:
        print('Obrigado por usar nosso programa')
        break
    else:
        print('Opção inválida, por gentiliza selecione uma das opções abaixo')


