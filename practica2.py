# ============================================
# Introducción a Python - Estructuras repetitivas
# ============================================

# -------- Ejercicio 1
N = 10
suma = 0
for i in range(1, N + 1):
    suma += i

print("La suma de los primeros", N, "números es:", suma)


# -------- Ejercicio 2
num = 5
factorial = 1
for i in range(1, num + 1):
    factorial *= i

print("El factorial de", num, "es:", factorial)


# -------- Ejercicio 3
num = 7

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# -------- Ejercicio 4
notas = [8, 9, 7, 10, 6]
suma = 0
contador = 0


for nota in notas:
    suma += nota
    contador += 1

promedio = suma / contador
print("El promedio de las notas es:", promedio)


# -------- Ejercicio 5
base = 2
exponente = 5
resultado = 1

for i in range(exponente):
    resultado *= base


print("El resultado de", base, "^", exponente, "es:", resultado)

# -------- Ejercicio 6
A = 1
B = 20
suma = 0

for i in range(A, B + 1):
    if i % 2 == 0:
        suma += i

print("La suma de los números pares entre", A, "y", B, "es:", suma)
