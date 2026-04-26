import tkinter as tk
import os

janela = tk.Tk() #Função para criar a tela
janela.title("Calculadora - AvançaTech")
janela.resizable(False,False) #Bloqueia a permissão para aumentar altura e largura na janela


def calcular() : 
    try:
        res = eval(entrada.get())
        entrada.delete(0, tk.END)
        entrada.insert(0, str(res))

    except:
        entrada.delete(0,tk.END)
        entrada.insert(0, "Erro")

    
entrada = tk.Entry(janela, font=('Arial', 24), justify="right")
entrada.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)

botoes = ['7', '8', '9', '/', '4', '5', '6' ,'*' ,'1', '2' ,'3', '-', '0', 'c', '=', '+']
linha, coluna = 1 ,0

for b  in botoes:
    comando = lambda x=b: entrada.insert(tk.END, x) if x not in['=', 'c'] else (calcular() if x == '=' else
        entrada.delete(0, tk.END))
    
    tk.Button(janela, text=b, font=('Arial', 14), command=comando).grid(row=linha, column=coluna,
       sticky="nsew", padx=2, pady=2 )
    
    coluna += 1
    if coluna > 3:
        coluna = 0
        linha += 1


janela.update_idletasks()
largura_janela = janela.winfo_reqwidth()
altura_janela = janela.winfo_reqheight()

largura_tela = janela.winfo_screenwidth()
altura_tela = janela.winfo_screenheight()
posicao_x = (largura_tela // 2) - (largura_janela // 2)
posicao_y = (altura_tela // 2)  - (altura_janela // 2)

janela.geometry(f'{largura_janela}x{altura_janela}+{posicao_x}+{posicao_y}')

caminho_base = os.path.dirname(os.path.abspath(__file__))
caminho_base = os.path.join(caminho_base, "img", "icone_calculadora.ico")

if os.path.exists(caminho_base):
    janela.iconbitmap(caminho_base)

janela.mainloop()