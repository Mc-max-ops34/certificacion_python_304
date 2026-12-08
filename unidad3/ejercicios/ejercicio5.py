#Ejemplo con x crear un archivo nuevo, si el archivo
#ya existe se genera error
try:
    with open("asistencias.txt","x", encoding="utf-8") as archivo:
        archivo.write("Hola queridos alumnos del 302\n")
        archivo.write("Es un placer programar con ustedes")
        print("Archivo creado")
except FileExistsError:
    print("El archivo ya existe")