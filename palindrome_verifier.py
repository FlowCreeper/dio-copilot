"""
Crie uma função que verifica se uma string é um palíndromo. 
Uma string é considerada um palíndromo se ela lê da mesma forma de trás para frente, ignorando diferenças entre maiúsculas e minúsculas.
Retorne True se a string for um palíndromo e False caso contrário.

Crie um exemplo de uso da função pegando a entrada do usuário e exibindo o resultado.
"""

def is_palindrome(s: str) -> bool:
    """Verifica se uma string é um palíndromo, ignorando maiúsculas e minúsculas.

    Args:
        s (str): A string a ser verificada.

    Returns:
        bool: True se a string for um palíndromo, False caso contrário.
    """
    # Normaliza a string para minúsculas
    s = s.lower()
    # Compara a string com sua reversa
    return s == s[::-1]

# Exemplo de uso
if __name__ == "__main__":
    user_input = input("Digite uma string para verificar se é um palíndromo: ")
    if is_palindrome(user_input):
        print(f'"{user_input}" é um palíndromo.')
    else:
        print(f'"{user_input}" não é um palíndromo.')