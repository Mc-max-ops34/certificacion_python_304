entradas = ("12", "doce", "0", "101", "25", " 8 ", "3.5", "1", "100")
total_piezas = 0
entradas_aceptadas = 0

for texto in entradas:
    print(f"entrada: {texto}")
    try:
        numero = int(texto)
        if 1 <= numero <= 100:
            print("aceptada")
            total_piezas += numero
            entradas_aceptadas += 1
        else:
            print("rechazada por fuera del de rango")
    except ValueError:
        print("rechazada por formato")
    print("fin de intento")

print(f"total de piezas: {total_piezas}")
print(f"entradas aceptadas: {entradas_aceptadas}")