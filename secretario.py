import random
import csv

def carregar_cidades():
    cidades = []

    with open("cidades_vizinhas.csv", mode="r", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo, delimiter=";")

        for linha in leitor:
            if len(linha) < 2:
                continue

            cidade1 = linha[0].strip()
            cidade2 = linha[1].strip()

            cidades.append(cidade1)
            cidades.append(cidade2)

    cidades = list(set(cidades))
    return cidades


class Pessoa:
    def __init__(self, nome, idade, telefone, cidade):
        self.nome = nome
        self.idade = idade
        self.telefone = telefone
        self.cidade = cidade
        self.next = None


class Elos:
    def __init__(self, cidades):
        self.head = None
        self.cidades = cidades

    def insert_end(self, nome, idade, telefone):
        cidade = random.choice(self.cidades)
        novo = Pessoa(nome, idade, telefone, cidade)

        if self.head is None:
            self.head = novo
            return

        atual = self.head
        while atual.next:
            atual = atual.next

        atual.next = novo

    def imprimir(self):
        atual = self.head
        while atual:
            print(f"Nome: {atual.nome} | Idade: {atual.idade} | Telefone: {atual.telefone} | Cidade: {atual.cidade}")
            atual = atual.next
    
    def buscar(self, nome):
        atual = self.head
        while atual:
            if atual.nome == nome:
                print(f"Nome: {atual.nome} | Idade: {atual.idade} | Telefone: {atual.telefone} | Cidade: {atual.cidade}")
                return
            elif atual.next == None:
                print("Pessoa não cadastrada. Tem certeza que o nome está certo?")
            atual = atual.next

    def qnt_fila(self):
        contador = 0
        atual = self.head
        while atual:
            contador += 1
            atual = atual.next

        print(f"São {contador} pessoas na fila")


cidades = carregar_cidades()

lista = Elos(cidades)
lista.insert_end("Pedro", 25, "7198855445")
lista.insert_end("Jose", 18, "71944411488")
lista.insert_end("Americo", 45, "1220000000")
lista.buscar("Americo")
lista.imprimir()
lista.qnt_fila()

#=======================================================


class No_Arvore:
    def __init__(self, pessoa):
        self.pessoa = pessoa
        self.esquerda = None    
        self.direita = None

class Arvore:
    def __init__(self):
        self.raiz = None

    def inserir(self, pessoa):
        novo = No_Arvore(pessoa)
        if self.raiz is None:
            self.raiz = novo
            return
        atual = self.raiz
        while True:
            if novo.pessoa.nome < atual.pessoa.nome:
                if atual.esquerda is None:
                    atual.esquerda = novo
                    break
                else:
                    atual = atual.esquerda

            else:
                if atual.direita is None:
                    atual.direita = novo
                    break
                else:
                    atual = atual.direita
