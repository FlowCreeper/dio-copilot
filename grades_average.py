"""
Crie um metodo que calcula a média de três notas fornecidas
Retorna a média arredondada para duas casas decimais.
Aciona um ValueError se alguma das notas não for numérica ou estiver fora do intervalo de 0 a 10.

Crie um exemplo de uso do método com tratamento de exceção.
"""

def calcular_media(nota1: float, nota2: float, nota3: float) -> float:
    """Calcula a média de três notas.

    Args:
        nota1: A primeira nota.
        nota2: A segunda nota.
        nota3: A terceira nota.

    Returns:
        float: A média das três notas arredondada para duas casas decimais.

    Raises:
        ValueError: Se alguma das notas não for numérica ou estiver fora do intervalo de 0 a 10.
    """
    try:
        notas = [float(nota1), float(nota2), float(nota3)]
    except ValueError:
        raise ValueError("Todas as notas devem ser numéricas.")
    if any(nota < 0 or nota > 10 for nota in notas):
        raise ValueError("As notas devem estar no intervalo de 0 a 10.")

    media = sum(notas) / 3
    return round(media, 2)

if __name__ == "__main__":
    try:
        # Solicita ao usuário três notas
        nota1 = input("Digite a primeira nota (0-10): ")
        nota2 = input("Digite a segunda nota (0-10): ")
        nota3 = input("Digite a terceira nota (0-10): ")

        # Calcula a média e exibe o resultado
        media = calcular_media(nota1, nota2, nota3)
        print("A média das notas é:", media)
    except ValueError as e:
        print("Erro:", e)