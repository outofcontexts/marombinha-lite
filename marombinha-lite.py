import tkinter as tk
import pyrebase
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import json
import collections

firebaseConfig={

 'apiKey': "AIzaSyChv2PftNK5x4hIgTZ2KsgVEAJFndoQQvA",
 'authDomain': "marmo-b5a4a.firebaseapp.com",
 'databaseURL': "https://marmo-b5a4a-default-rtdb.firebaseio.com",
 'projectId': "marmo-b5a4a",
 'storageBucket': "marmo-b5a4a.appspot.com",
 'messagingSenderId': "334142439303",
 'appId': "1:334142439303:web:68cbc45e2c106bfcc35d22",
 'measurementId': "G-DZESFLDWQB"

};

firebase2 = pyrebase.initialize_app(firebaseConfig)
db = firebase2.database()
doc_ref = db.child(u'treinos').child(u'treinos')

class TelaInicio:
   def __init__(self, root):
       self.root = root
       self.root.title("Marombinha - Seu App de Academia")
       self.root.attributes('-fullscreen', False)
       self.root.configure(bg="#f0f0f0")


       self.logo = Image.open("C:/Users/yarth/Downloads/1348506.jpeg")
       self.logo = self.logo.resize((150, 150))
       self.logo = ImageTk.PhotoImage(self.logo)
       self.label_logo = tk.Label(root, image=self.logo, bg="#f0f0f0")
       self.label_logo.pack(pady=50)


       self.label_nome = tk.Label(root, text="Digite seu nome:", font=('Arial', 20), bg="#f0f0f0")
       self.label_nome.pack()
       self.entry_nome = tk.Entry(root, font=('Arial', 20))
       self.entry_nome.pack(pady=10)


       self.botao_iniciar = tk.Button(root, text="Iniciar", command=self.iniciar_aplicativo, font=('Arial', 20), bg="#4caf50", fg="white")
       self.botao_iniciar.pack(pady=20)


       self.treinos = {}


   def iniciar_aplicativo(self):
       nome = self.entry_nome.get().strip()
       if nome:
           self.treinos[nome] = []
           self.root.destroy()
           root = tk.Tk()
           app = MarombinhaApp(root, nome, self.treinos)
           root.attributes('-fullscreen', False)
           root.mainloop()
       else:
           messagebox.showwarning("Atenção", "Digite seu nome!")


class MarombinhaApp:
    firebase_url = "https://marmo-b5a4a-default-rtdb.firebaseio.com/treinos/treinos.json"
    auth_key = 'cdPS9mvTvbZDDY3fFtRzGnVLWz9v9Zigpj4yFIL8'

    def __init__(self, root, nome, treinos):
        self.root = root
        self.root.title(f"Marombinha - Bem-vindo, {nome}")
        self.root.attributes('-fullscreen', False)
        self.root.configure(bg="#f0f0f0")

        self.treinos = treinos
        self.nome = nome

        self.exercicios = []

        self.exercicio_entry = tk.Entry(root, width=40, font=('Arial', 20))
        self.exercicio_entry.grid(row=0, column=0, padx=5, pady=5, columnspan=2)
        self.exercicio_entry.configure(bg="white", highlightbackground="#cccccc", highlightcolor="#cccccc", highlightthickness=1)

        self.adicionar_exercicio_button = tk.Button(root, text="Adicionar Exercício", command=self.adicionar_exercicio, font=('Arial', 20), bg="#4caf50", fg="white")
        self.adicionar_exercicio_button.grid(row=0, column=2, padx=5, pady=5)

        self.lista_exercicios = tk.Listbox(root, width=50, height=15, font=('Arial', 20))
        self.lista_exercicios.grid(row=1, column=0, columnspan=3, padx=5, pady=5)
        self.lista_exercicios.configure(bg="white", highlightbackground="#cccccc", highlightcolor="#cccccc", highlightthickness=1)

        self.marcar_concluido_button = tk.Button(root, text="Marcar Concluído", command=self.marcar_concluido, font=('Arial', 20), bg="#2196f3", fg="white")
        self.marcar_concluido_button.grid(row=2, column=0, padx=5, pady=5)

        self.remover_exercicio_button = tk.Button(root, text="Remover Exercício", command=self.remover_exercicio, font=('Arial', 20), bg="#f44336", fg="white")
        self.remover_exercicio_button.grid(row=2, column=1, padx=5, pady=5)

        self.salvar_treino_button = tk.Button(root, text="Salvar Treino", command=self.salvar_treino, font=('Arial', 20), bg="#ffc107", fg="black")
        self.salvar_treino_button.grid(row=2, column=2, padx=5, pady=5)

        # Adicionando aba de histórico de treinos
        self.notebook = ttk.Notebook(root)
        self.notebook.grid(row=3, column=0, columnspan=3, padx=5, pady=5)

        self.frame_historico = tk.Frame(self.notebook, bg="#f0f0f0")
        self.notebook.add(self.frame_historico, text="Histórico de Treinos")




    def adicionar_exercicio(self):
       exercicio = self.exercicio_entry.get().strip()
       if exercicio:
           self.exercicios.append(exercicio)
           self.atualizar_lista_exercicios()
           self.exercicio_entry.delete(0, tk.END)
       else:
           messagebox.showwarning("Atenção", "Digite um exercício!")


    def atualizar_lista_exercicios(self):
       self.lista_exercicios.delete(0, tk.END)
       for i, exercicio in enumerate(self.exercicios, start=1):
           self.lista_exercicios.insert(tk.END, f"{i}. {exercicio}")


    def marcar_concluido(self):
       selecionados = self.lista_exercicios.curselection()
       if selecionados:
           indice = selecionados[0]
           exercicio = self.exercicios[indice]
           self.exercicios[indice] = f"{exercicio} - Concluído"
           self.atualizar_lista_exercicios()


    def remover_exercicio(self):
       selecionados = self.lista_exercicios.curselection()
       if selecionados:
           indice = selecionados[0]
           del self.exercicios[indice]
           self.atualizar_lista_exercicios()


    def salvar_treino(self):
       if self.exercicios:
           self.treinos[self.nome].append(self.exercicios.copy())
           self.save_treinos()
           messagebox.showinfo("Sucesso", "Treino salvo com sucesso!")
           self.exercicios.clear()
           self.atualizar_lista_exercicios()
       else:
           messagebox.showwarning("Atenção", "Adicione exercícios ao treino antes de salvá-lo!")


    def save_treinos(self):
       doc_ref.set({
           u'treinos': self.treinos[self.nome]
       })


if __name__ == "__main__":
   root = tk.Tk()
   tela_inicio = TelaInicio(root)
   root.mainloop()