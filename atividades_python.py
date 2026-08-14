"""Atividades Python - Listas, Funções, Strings, POO"""

# 1
numeros = [15, 42, 8, 23, 99, 5, 67, 34, 12, 56]
print("Lista de números:", numeros)


# 1
def analisar_numeros(lista):
    if not lista:
        return None, None, None
    maior = max(lista)
    menor = min(lista)
    media = sum(lista) / len(lista)
    return maior, menor, media


maior, menor, media = analisar_numeros(numeros)
print(f"\nMaior valor: {maior}")
print(f"Menor valor: {menor}")
print(f"Média: {media:.2f}")


# 2
def contar_vogais(texto):
    vogais = "aeiouAEIOU"
    return sum(1 for letra in texto if letra in vogais)


def texto_invertido(texto):
    return texto[::-1]


def eh_palindromo(texto):
    texto_limpo = texto.replace(" ", "").lower()
    return texto_limpo == texto_limpo[::-1]


texto_teste = "A man a plan a canal Panama"
print(f"\nTexto: '{texto_teste}'")
print(f"Vogais: {contar_vogais(texto_teste)}")
print(f"Invertido: {texto_invertido(texto_teste)}")
print(f"Palíndromo: {eh_palindromo(texto_teste)}")


# 3
nomes = ["Ana", "Bruno", "Carlos", "Ana", "Bruno", "Ana"]
print(f"\nLista de nomes: {nomes}")

contador_nomes = {}
for nome in nomes:
    contador_nomes[nome] = contador_nomes.get(nome, 0) + 1
print(f"Frequência: {contador_nomes}")

nomes_repetidos = list(set([nome for nome in nomes if nomes.count(nome) > 1]))
nomes_repetidos.sort()
print(f"Nomes repetidos: {nomes_repetidos}")



# 4 - Classe simples
class Pessoa:
    def __init__(self, nome, idade, email):
        self.nome = nome
        self._idade = None
        self.email = email
        self.idade = idade
    
    @property
    def idade(self):
        return self._idade
    
    @idade.setter
    def idade(self, valor):
        if valor < 0:
            raise ValueError("A idade não pode ser negativa!")
        self._idade = valor
    
    def __str__(self):
        return f"Nome: {self.nome} | Idade: {self._idade} | Email: {self.email}"
    
    def exibir_informacoes(self):
        print(self)
    
    def aniversario(self):
        self._idade += 1
        print(f"🎂 {self.nome} fez aniversário! Agora tem {self._idade} anos.")


print(f"\n--- Classe Pessoa ---")
p1 = Pessoa("João Silva", 25, "joao@email.com")
p2 = Pessoa("Maria Santos", 30, "maria@email.com")
p3 = Pessoa("Pedro Costa", 28, "pedro@email.com")

pessoas = [p1, p2, p3]
for pessoa in pessoas:
    pessoa.exibir_informacoes()

print(f"\n--- Testando Aniversário ---")
p1.aniversario()

print(f"\n--- Testando Validação ---")
try:
    p_invalida = Pessoa("Test", -5, "test@email.com")
except ValueError as e:
    print(f"Erro: {e}")


# 5 - Herança
class Aluno(Pessoa):
    def __init__(self, nome, idade, email, matricula, curso):
        super().__init__(nome, idade, email)
        self.matricula = matricula
        self.curso = curso
    
    def exibir_dados_aluno(self):
        print(f"--- Aluno ---")
        print(f"Nome: {self.nome}")
        print(f"Idade: {self.idade}")
        print(f"Email: {self.email}")
        print(f"Matrícula: {self.matricula}")
        print(f"Curso: {self.curso}")


print(f"\n--- Herança - Aluno ---")
a1 = Aluno("Alice Silva", 20, "alice@aluno.com", "2024001", "Engenharia de Software")
a2 = Aluno("Bob Santos", 21, "bob@aluno.com", "2024002", "Ciência da Computação")
a3 = Aluno("Carol Costa", 19, "carol@aluno.com", "2024003", "Engenharia de Software")

a1.exibir_dados_aluno()
print()
a2.exibir_dados_aluno()


# 6 - Composição
class Curso:
    def __init__(self, nome, codigo):
        self.nome = nome
        self.codigo = codigo
        self.alunos = []
    
    def adicionar_aluno(self, aluno):
        if isinstance(aluno, Aluno):
            self.alunos.append(aluno)
            print(f"✓ {aluno.nome} adicionado ao curso {self.nome}")
        else:
            print("Erro: Deve ser um Aluno")
    
    def listar_alunos(self):
        print(f"\n--- Alunos do Curso: {self.nome} ({self.codigo}) ---")
        if not self.alunos:
            print("Nenhum aluno cadastrado.")
        else:
            for i, aluno in enumerate(self.alunos, 1):
                print(f"{i}. {aluno.nome} - {aluno.matricula}")
    
    def __str__(self):
        return f"Curso: {self.nome} ({self.codigo}) - {len(self.alunos)} aluno(s)"


print(f"\n--- Composição ---")
curso1 = Curso("Engenharia de Software", "ENG-001")
curso2 = Curso("Ciência da Computação", "CC-001")

curso1.adicionar_aluno(a1)
curso1.adicionar_aluno(a3)
curso2.adicionar_aluno(a2)

curso1.listar_alunos()
curso2.listar_alunos()

print(f"\n{curso1}")
print(f"{curso2}")


# 7 - Mini-desafio
class SistemaGerenciamento:
    def __init__(self):
        self.cursos = {}
    
    def cadastrar_curso(self, nome, codigo):
        if codigo in self.cursos:
            print(f"❌ Curso {codigo} já existe!")
        else:
            self.cursos[codigo] = Curso(nome, codigo)
            print(f"✓ Curso '{nome}' cadastrado!")
    
    def listar_cursos(self):
        if not self.cursos:
            print("\n❌ Nenhum curso!")
        else:
            print(f"\n--- Cursos ({len(self.cursos)}) ---")
            for codigo, curso in self.cursos.items():
                print(f"  {curso}")
    
    def adicionar_aluno_curso(self, codigo_curso, aluno):
        if codigo_curso not in self.cursos:
            print(f"❌ Curso {codigo_curso} não encontrado!")
        else:
            self.cursos[codigo_curso].adicionar_aluno(aluno)
    
    def listar_alunos_curso(self, codigo_curso):
        if codigo_curso not in self.cursos:
            print(f"❌ Curso não encontrado!")
        else:
            self.cursos[codigo_curso].listar_alunos()


print(f"\n{'='*60}")
print("MINI-DESAFIO: SISTEMA DE GERENCIAMENTO DE CURSOS")
print(f"{'='*60}")

sistema = SistemaGerenciamento()

print("\n--- Cadastrando Cursos ---")
sistema.cadastrar_curso("Engenharia de Software", "ENG-001")
sistema.cadastrar_curso("Ciência da Computação", "CC-001")
sistema.cadastrar_curso("Análise e Desenvolvimento de Sistemas", "ADS-001")

sistema.listar_cursos()

print("\n--- Adicionando Alunos ---")
aluno1 = Aluno("Lucas Silva", 20, "lucas@aluno.com", "2024004", "ENG")
aluno2 = Aluno("Juliana Santos", 21, "juliana@aluno.com", "2024005", "CC")
aluno3 = Aluno("Roberto Costa", 22, "roberto@aluno.com", "2024006", "ADS")
aluno4 = Aluno("Fernanda Lima", 20, "fernanda@aluno.com", "2024007", "ENG")

sistema.adicionar_aluno_curso("ENG-001", aluno1)
sistema.adicionar_aluno_curso("ENG-001", aluno4)
sistema.adicionar_aluno_curso("CC-001", aluno2)
sistema.adicionar_aluno_curso("ADS-001", aluno3)

print("\n--- Listando Alunos por Curso ---")
sistema.listar_alunos_curso("ENG-001")
sistema.listar_alunos_curso("CC-001")
sistema.listar_alunos_curso("ADS-001")

print(f"\n{'='*60}\n")
