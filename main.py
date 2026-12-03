def saludar(nombre, edad):
    return f"Hola, {nombre}. Tienes {edad} años."

nombre = input("Introduce tu nombre: ")
edad = input("Introduce tu edad: ")

print(saludar(nombre, edad))