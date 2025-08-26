class Livro:
    def __init__(self, livro, autor, disponivel):
        self.livro = livro
        self.autor = autor
        self.disponivel = True

    def emprestar(self):
        if self.disponivel:
            self.disponivel = False
            print(f"Livro {self.livro} de {self.autor} foi adicionado ao seu inventário") 
        
        else: 
            print(f"Livro {self.livro} não disponível")

    def devolver(self):
        self.disponivel = True
        print(f"Obrigado(a) pela leitura. Livro {self.livro} de {self.autor} devolvido.")




