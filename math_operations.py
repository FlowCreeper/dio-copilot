"""
Crie um metodo que recebe dois números e um operador matemático (+, -, *, /).
Retorna o resultado da operação entre os dois números.
Aciona um erro caso algum dos valores não seja numérico ou o operador seja inválido.

Crie um exemplo de uso do método com tratamento de exceção.
"""


def operar_numeros(num1: float, num2: float, operador: str) -> float:
    """Realiza uma operação matemática entre dois números com base no operador fornecido.

    Args:
        num1: O primeiro número.
        num2: O segundo número.
        operador: O operador matemático como uma string ('+', '-', '*', '/').

    Returns:
        float: O resultado da operação matemática.

    Raises:
        ValueError: Se algum dos valores não for numérico ou o operador for inválido.
    """
    try:
        num1 = float(num1)
        num2 = float(num2)
    except ValueError:
        raise ValueError("Ambos os valores devem ser numéricos.")

    match operador:
        case "+":
            return num1 + num2
        case "-":
            return num1 - num2
        case "*":
            return num1 * num2
        case "/":
            if num2 == 0:
                raise ValueError("Divisão por zero não é permitida.")
            return num1 / num2
        case _:
            raise ValueError("Operador inválido. Use '+', '-', '*', ou '/'.")


if __name__ == "__main__":
    try:
        # Solicita ao usuário dois números e um operador
        num1 = input("Digite o primeiro número: ")
        num2 = input("Digite o segundo número: ")
        operador = input("Digite o operador (+, -, *, /): ")

        # Realiza a operação e exibe o resultado
        resultado = operar_numeros(num1, num2, operador)
        print("Resultado da operação:", resultado)
    except ValueError as e:
        print("Erro:", e)
