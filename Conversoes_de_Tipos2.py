# EX1
# O usuário digitou "25" como sua idade em um formulário.
# Converta para inteiro e calcule a idade que ele terá
# daqui a 5 anos.

print("===============================")
print("Exercicio 1:")
idade = "25"
idade_inteiro = int(25)
idade_futura = int(25) + 5
print("Resultado Final:", idade_futura)


# EX2
# Converta o número de ponto flutuante 7.999
# para inteiro e observe o resultado.
print("===============================")
print("Exercicio 2:")
numero = float(7.999)
numero2 = int(numero)
print("Resultado Final:", numero2)
print(type(numero2))

# EX3
# Converta a string "-3.14" para float
# e multiplique o resultado por 2.
print("===============================")
print("Exercicio 3:")
n1 = "-3.14"
n2 = float(n1)
calc = n2 * 2
final = calc
print("Resultado Final:", final)

# EX4
# Tente converter a string "cento e vinte"
# para inteiro e observe o que acontece.

"""
n1 = "cento e vinte"
nfinal = int(n1)
print(nfinal)
print("===============================")
"""

# EX5
# Converta o número 42 para string
# e concatene com a palavra " respostas".

print("===============================")
print("Exercicio 5:")
n1 = 42
convert = str(n1)
resultado_final = convert + " respostas"
print(resultado_final)

# EX6
# Use a função complex() para criar
# um número complexo com parte real 3
# e parte imaginária 5.

print("===============================")
print("Exercicio 6:")
n_complex = complex(3, 5)
nfinal = complex(3, 5)
print("Valor:", nfinal)

# EX7
# Converta o número 0 para booleano
# e mostre o resultado.
print("===============================")
print("Exercicio 7:")
n1 = 0
n2 = bool(n1)
print(n2)

# EX8
# Converta o número -100 para booleano
# e mostre o resultado.
print("===============================")
print("Exercicio 8:")
n1 = -100
n2 = bool(n1)
print(n2)

# EX9
# Converta o número 3.1415 para inteiro
# e depois para string, tudo em uma única linha.
print("===============================")
print("Exercicio 9:")
numero = str(int(3.1415))
print(numero)


# EX10
# Some um número inteiro (5) com um float (2.3)
# e verifique qual é o tipo do resultado.

print("===============================")
print("Exercicio 10:")
numero = 5 + 2.3
print(numero)
print(type(numero))
print("===============================")