def saudacao(nome:str) -> Nome:
    print(f"Olá, {nome}!")


saudacao("Turma")

def calcular_total(precos: list[float]) -> float:
    return sum(precos)


valores = [10.0, 25.5, 4.5]
print(calcular_total(valores))