from tkinter import *
from time import strftime
from datetime import datetime

def descobrir_período_do_dia():
    hora = datetime.now().hour
    if 6 <= hora < 12:
        return "#05BDEB"
    elif 12 <= hora < 18:
        return "#DCEB0C"
    else: 
        return "#24243F"
    
def atualizar_relogio():
    horario_atual = strftime("%H:%M:%S %p")
    cor_fundo = descobrir_período_do_dia()
    rotulo_relogio.config(text=horario_atual)
    janela.config(bg=cor_fundo)
    rotulo_relogio.config(bg=cor_fundo)
    rotulo_relogio.after(1000,atualizar_relogio)

janela = Tk()
janela.title("Relógio Digital")
janela.geometry("400x200")
janela.resizable(False, False)

rotulo_relogio = Label(
    janela,
    text="00:00:00",
    font=("Digital-7", 50, "bold"),
    foreground="#000080",
)

rotulo_relogio.pack(pady=25)

atualizar_relogio()

print("Relógio ligado")
janela.mainloop()
print("Relógio desligado")