from livro import Livro

class Usuario:
    
    def __init__(self, nome):
        self.nome = nome
        self.livros = [] #lista de livros que foram emprestados

    def pegar_livros(self, livro):
        if livro.disponivel:
            self.livros.append(livro)
            return livro.emprestar()

        else:
            return "\nLivro indisponível"

    def devolver_livros(self, livro):
        if livro in self.livros:
            self.livros.remove(livro)
            return livro.devolver()

        else:
            return "\nVocê não possui esse livro."


    def livros_emprestados(self):
        if not self.livros:
            print("\nVocê não possui livros emprestados.")

        else:
            for livro in self.livros:
                print(f"\n - {livro.titulo}, {livro.autor}")


teste1 = Usuario("Maria")
livro1 = Livro("Iracema", "Jose de Alencar", True)
livro2 = Livro("Biblia", "Versão Almeida", True)

print(teste1.pegar_livros(livro1))
print(teste1.pegar_livros(livro2))
teste1.livros_emprestados()

print(teste1.devolver_livros(livro1))
teste1.livros_emprestados()