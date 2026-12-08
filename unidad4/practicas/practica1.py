def convertir_minutos_horas(minutos):
    horas = minutos // 60
    restantes = minutos % 60
    return horas, restantes

try:
    minutos = int(input("ingresa los minutos:"))
except ValueError:
    print("error: ingresa un numero entero")
else:
    if minutos < 0:
        print("error: no se permiten numeros negativos")
    else:
        horas, resto = convertir_minutos_horas(minutos)
        print(f"{minutos} minutos son {horas} horas y {resto} minutos")
finally:
    print("fin")