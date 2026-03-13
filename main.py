nome = "Pedro"
idade = 17
altura = 1.87
estudante = True

# Lista (mutável)
notas = [8, 7, 9]
notas.append(10)

# Tupla (imutável)
coordenada = (10, 20)

# Dicionário (chave e valor)
aluno = {
    "nome": "Pedro",
    "turma": "3C"
}

# Conjuntos (elementos únicos)
numeros = {1,1,1,1,2,2,2,2,3,3,3}
print(numeros)

# Type hints (opcional)
nome2: str = "Pedro"
idade2: int = 17
altura2: float = 1.87
estudante2: bool = True


# Função em Python
def somar(a: int, b: int) -> int:
    return a + b

from typing import Final

MAX_TENTATIVAS: Final[int] = 3