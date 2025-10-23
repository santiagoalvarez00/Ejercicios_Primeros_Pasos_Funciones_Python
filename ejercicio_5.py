
"""

Realizar un programa que por medio del número del mes
indique el nombre del mes que le corresponde al número.

print("Digite un número del 1 al 12")
num = int(input())

match num:
    case 1:
        print("Enero")
    case 2:
        print("Febrero")
    case 3:
        print("Marzo")
    case 4:
        print("Abril")

"""

# --------------------------------------------------
#                   SWITCH-MATCH
# --------------------------------------------------

# ZONA DE CLASES

def capturar():
    print("Digite un número del 1 al 12")
    numero = int(input())
    return numero

def bucle(numero):
    match numero:
        case 1:
            mes = "Enero"
        case 2:
            mes = "Febrero"
        case 3:
            mes = "Marzo"
        case 4:
            mes = "Abril"
        case 5:
            mes = "Mayo"
        case 6:
            mes = "Junio"
        case 7: 
            mes = "Julio"
        case 8: 
            mes = "Agosto"
        case 9:
            mes = "Septiembre"
        case 10:
            mes = "Octubre"
        case 11:
            mes = "Noviembre"
        case 12:
            mes = "Diciembre"
        case _:
            mes = "El número que ingreso no está en el rango."
    return mes

def imprimir(mes):
    print(mes)    

# --------------------------------------------------

# ZONA DE CÓDIGO PRINCIPAL

obj_capturar = capturar()
obj_bucle = bucle(obj_capturar)
obj_imprimir = imprimir(obj_bucle)

# --------------------------------------------------
