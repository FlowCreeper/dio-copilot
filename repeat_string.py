"""
Crie um metodo que recebe uma string e um número inteiro positivo n.
Retorna a string repetida n vezes.
Aciona um ValueError se n for menor que zero.
"""


def repetir_string(string: str, n: int) -> str:
    """Repete uma string n vezes e adiciona espaço entre elas.

    Args:
        string (str): A string a ser repetida.
        n (int): O número de vezes que a string deve ser repetida.

    Returns:
        str: A string repetida n vezes com espaço entre elas.

    Raises:
        ValueError: Se n for menor que zero.
    """
    if n < 0:
        raise ValueError("O número de repetições deve ser um inteiro positivo ou 0.")
    return ((string + " ") * n).rstrip()


"""Exemplo de uso do método repetir_string, com tratamento de exceção."""
if __name__ == "__main__":
    try:
        # Solicita ao usuário uma string e um número inteiro positivo
        string = input("Digite uma string: ")
        n = int(input("Digite um número inteiro positivo: "))

        # Repete a string e exibe o resultado
        resultado = repetir_string(string, n)
        print("String repetida:", resultado)
    except ValueError as e:
        print("Erro:", e)
