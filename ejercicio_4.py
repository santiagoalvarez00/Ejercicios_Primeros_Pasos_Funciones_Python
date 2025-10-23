
"""

Crear un programa que solicite la cantidad de números que
el usuario va a digitar y calcular el acumulado de la
lista de números entrados por consola.

suma = 0
print("Digite la cantidad números para sumar: ")
cantidad = int(input()) (Estar pendiente a los tipos)

for i in range(cantidad):
    print("Digite el número " + str(i+1) + ": ")
    numero = int(input())
    suma = suma + numero

print("La sumatoria total es: " + str(suma))

"""


# --------------------------------------------------
#                   FOR
# --------------------------------------------------

# ZONA DE CLASES

def capturar():
    cantidad = int(input("Digite la cantidad de números a sumar: "))
    return cantidad

def bucle(cantidad):    
    suma = 0
    for i in range(cantidad):
        print("Digite el número " + str(i+1)+": ")
        numero = int(input())
        suma = suma + numero 
    return suma 

def imprimir(suma):
    print ("La sumatoria total es: " + str(suma))
    
# --------------------------------------------------

# ZONA DE CÓDIGO PRINCIPAL

obj_capturar = capturar()
obj_bucle = bucle(obj_capturar)
obj_imprimir = imprimir(obj_bucle)

# --------------------------------------------------
