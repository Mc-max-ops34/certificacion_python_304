def calcular(a,b,c):
    total_sin_Iva = a + b + c 
    print(f"el precio sin Iva es: {total_sin_Iva}")
    return total_sin_Iva

def calcular_Iva(total_sin_Iva):
    Iva = total_sin_Iva * 0.16
    print(f"el Iva es: {Iva}")
    return Iva

def venta_total(total_sin_Iva, Iva):
    venta_total = total_sin_Iva + Iva
    print(f"el precio con Iva es: {venta_total}")
    return venta_total

total_sin_Iva = calcular(100,200,300)
Iva_valor = calcular_Iva(total_sin_Iva)
venta_fin = venta_total(total_sin_Iva,Iva_valor)
