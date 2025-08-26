class Livro:
    def __init__(self, titulo, autor, disponivel=True):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = disponivel

    def emprestar(self):
        if self.disponivel:
            self.disponivel = False
            return f"\nLivro {self.titulo} de {self.autor} foi adicionado ao seu inventário"
        
        else: 
            return f"\nLivro {self.titulo} não disponível"

    def devolver(self):
        self.disponivel = True
        return f"\nObrigado(a) pela leitura. Livro {self.titulo} de {self.autor} devolvido."




