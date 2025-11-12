# =====================================================
# GERADOR DE SENHAS ALEATÓRIAS 🔐
# Autor: Carlos Henrique
# Descrição: Gera senhas seguras com letras, números e símbolos.
# =====================================================

# olha o conjunto de importações:
import random
import string
import os

# Limpar a tela (opcional, apenas visual)
os.system('cls' if os.name == 'nt' else 'clear')

print("=" * 45)
print(f"{'GERADOR DE SENHAS ALEATÓRIAS EM PYTHON':^45}")
print("=" * 45)

# Solicita o tamanho da senha
tamanho = int(input("\nInforme o tamanho desejado da senha: "))

# Combina todos os tipos de caracteres possíveis
caracteres = string.ascii_letters + string.digits + string.punctuation

# Gera a senha aleatória usando compreensão de lista e random.choice
senha = ''.join(random.choice(caracteres) for _ in range(tamanho))

# Exibe o resultado formatado
print("\n🔒 Sua senha gerada é:")
print("=" * 45)
print(f"{senha}")
print("=" * 45)
print("\nDica: guarde sua senha em local seguro! 🧠")
