from validaciones import validar_rut, validar_nombre
from config import DIAS

def pedir_rut():
    while True:
        rut = input("Ingrese RUT (formato 12345678-5): ").strip()
        if validar_rut(rut):
            return rut
        print("❌ RUT inválido. Intente nuevamente.")

def pedir_nombre():
    while True:
        nombre = input("Ingrese nombre completo (mínimo 1 nombre + 2 apellidos): ").strip()
        if validar_nombre(nombre):
            return nombre
        print("❌ Nombre inválido. Debe contener al menos 3 palabras y solo letras.")

def pedir_genero():
    while True:
        genero = input("Ingrese género (F/M): ").strip().upper()
        if genero in ("F", "M"):
            return "Femenino" if genero == "F" else "Masculino"
        print("❌ Debe ingresar F o M.")

def pedir_edad():
    while True:
        edad = input("Ingrese edad: ")
        if edad.isdigit() and 1 <= int(edad) <= 120:
            return int(edad)
        print("❌ Edad inválida.")

def pedir_dia():
    print("\nSeleccione el día de la función:")
    for key, value in DIAS.items():
        print(f"  {key}) {value}")

    while True:
        try:
            dia = int(input("Ingrese una opción (1-7): "))
            if dia in DIAS:
                return dia, DIAS[dia]
            print("❌ Opción fuera de rango.")
        except:
            print("❌ Debe ingresar un número válido.")
