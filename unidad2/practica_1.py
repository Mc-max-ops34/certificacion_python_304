def calcular_promedio(calificaciones):
    return sum(calificaciones)/4

cal1=float(input("ingresa tu primera calificacion:"))
cal2=float(input("ingresa tu segunda calificacion:"))
cal3=float(input("ingresa tu tercera calificacion:"))
cal4=float(input("ingresa tu cuarta calificacion:"))

print(calcular_promedio([cal1,cal2,cal3,cal4]))