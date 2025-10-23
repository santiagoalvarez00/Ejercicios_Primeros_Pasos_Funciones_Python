
"""

Realizar un programa que la variable sea diferente a cero
este pidiendo un valor por consola e indicar si el número
difita es par o impar.

num = 1;
while num != 0:
    print("Digite un número: ")
    num = int(input())
    if num % 2 == 0:
        print("El número es par.")
    else:
        print("El número es impar.")
        
print("Finalizado el programa.")

"""


# --------------------------------------------------
#                   WHILE
# --------------------------------------------------

# ZONA DE CLASES

def capturar():
    print("Digite un número: ")
    numero = int(input())
    return numero
    
def bucle():
    numero = 1
    while numero!=0: 
        
        numero = capturar()
        
        if numero % 2 == 0:
            imprimir = "El número es par."
            return imprimir
        else: 
            imprimir = "El número es impar."
            return imprimir
        
def imprimir(imprimir):
    print(imprimir)
    
# --------------------------------------------------

# ZONA DE CÓDIGO PRINCIPAL
    
obj_bucle = bucle()
obj_imprimir = imprimir(obj_bucle)

# --------------------------------------------------
