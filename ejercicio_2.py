
"""

Desarrollar un programa que permita seleccionar por consola 
una opción y se muestre un a lista opcinoes (Menú)

def capturar():
    if print("Digite la letra 'A' para Actualizar Sitema"):
        
    else:
        print("Digite la letra 'E' para Eliminar Catálogo")
        print("Digite la letra 'C' para Crear Productos")
        print("Digite la letra 'S' para Salir del Programa")
        return letra
        
"""


# --------------------------------------------------
#                   DO-WHILE
# --------------------------------------------------

# ZONA DE CLASES
        
def capturar():
    print(
        """
Digite la letra 'A' para Actualizar Sistema.
Digite la letra 'E' para Eliminar Catálogo.
Digite la letra 'C' para Crear Productos.
Digite la letra 'S' para Salir del Programa.
        """
    )
    letra = str(input("Ingrese una letra: "))
    return letra

def bucle(letra):
    while True:
        if letra == "A" or letra == "a":
            imprimir = "Actulizando Sistema..."
            return imprimir
        elif letra == "E" or letra == "e":
            imprimir = "Eliminando del Catálogo..."
            return imprimir
        elif letra == "C" or letra == "c":
            imprimir = "Creando Productos..."
            return imprimir
        elif letra == "S" or letra == "s":
            imprimir = "Finalizó con Exito."
            return imprimir
        else: 
            return "Opción no valida."
        

def imprimir(imprimir):
    print(imprimir)
# --------------------------------------------------    
    
# ZONA MAIN

obj_capturar = capturar()
obj_bucle = bucle(obj_capturar)
obj_imprimir = imprimir(obj_bucle) 

# --------------------------------------------------
