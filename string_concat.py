"""Recebe dois dados diferentes do usuário e os concatena em uma única string."""


def concatenar_dados(dado1: str, dado2: str) -> str:
    """Concatena dois dados em uma única string e adiciona espaço entre eles.

    Args:
        dado1: O primeiro dado a ser concatenado.
        dado2: O segundo dado a ser concatenado.

    Returns:
        str: A concatenação dos dois dados como uma string com um espaço entre eles.
    """
    return str(dado1) + " " + str(dado2)


if __name__ == "__main__":
    # Solicita ao usuário dois dados
    dado1 = input("Digite o primeiro dado: ")
    dado2 = input("Digite o segundo dado: ")

    # Concatena os dados e exibe o resultado
    resultado = concatenar_dados(dado1, dado2)
    print("Dados concatenados:", resultado)
