"""
Crie um metodo que recebe um número inteiro positivo.
Retorna "Par" se o número for par e "Ímpar" se o número for ímpar.
Aciona um ValueError se o número for negativo, zero ou não for um inteiro.

Crie um exemplo de uso do método com tratamento de exceção.
"""


def verificar_par_ou_impar(numero: str) -> str:
    """Verifica se um número é par ou ímpar.

    Args:
        numero: O número a ser verificado.

    Returns:
        str: "Par" se o número for par, "Ímpar" se for ímpar.

    Raises:
        ValueError: Se o número for negativo, zero ou não for um inteiro.
    """
    if not numero.isdigit():
        raise ValueError("O número deve ser um inteiro positivo")
    if numero <= 0:
        raise ValueError("O número deve ser maior que zero.")

    return "Par" if numero % 2 == 0 else "Ímpar"


if __name__ == "__main__":
    try:
        # Solicita ao usuário um número inteiro positivo
        numero = int(input("Digite um número inteiro positivo: "))

        # Verifica se o número é par ou ímpar e exibe o resultado
        resultado = verificar_par_ou_impar(numero)
        print("O número é:", resultado)
    except ValueError as e:
        print("Erro:", e)
