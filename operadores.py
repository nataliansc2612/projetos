saldo = 500
print(saldo)
saldo += 200
print(saldo)
saldo -= 100
print(saldo)
saldo *= 2
print(saldo)
saldo //= 2
print(saldo)
saldo /= 2
print(saldo)
saldo %= 280
print(saldo)
saldo **= 2
print(saldo)


# Operadores lógicos

saldo = 1000
saque = 200
limite = 100
conta_especial = True

saldo >= saque and saque <= limite or conta_especial and saldo >= saque

(saldo >= saque and saque <= limite) or (conta_especial and saldo >= saque)


