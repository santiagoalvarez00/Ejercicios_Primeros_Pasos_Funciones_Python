
"""

Realizar un programa en donde le solicite al usuario un 
número y el programa identifique lo siguiente: 
-   Si el número es positivo.
-   Si el número es negativo.
-   Si el número es neutro.

print("Digite un número: ")
numero = int(input())

if numero > 0:
    print("El número es positivo.")
elif numero == 0:
    print("El número es neutro.")
else: 
    print("El número es negativo.")

"""


# --------------------------------------------------
#                   IF - ELIF - ELSE
# --------------------------------------------------

# ZONA DE CLASES

def capturar():
    numero = int(input("Digite un número: "))
    return numero

def bucle(numero):
    if numero > 0:
        imprimir = "El número es positivo"
    elif numero == 0:
        imprimir = "El número es neutro."
    else: 
        imprimir = "El número es negativo."   
    return imprimir
        
def imprimir(imprimir):
    print(imprimir)

# --------------------------------------------------      

# ZONA DE CÓDIGO PRINCIPAL 

dato_numero = capturar()
dato_bucle = bucle(dato_numero)
dato_imprimir = imprimir(dato_bucle)

# --------------------------------------------------