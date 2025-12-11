from config import PRECIO_BASE

def calcular_precio_final(edad, genero, dia):
    precio = PRECIO_BASE
    beneficios = []

    # Descuento por edad
    if edad < 12 or edad > 60:
        precio *= 0.5
        beneficios.append("✔ Descuento 50% por edad")

    # Lunes popular
    if dia == 1:
        precio *= 0.8
        beneficios.append("✔ Descuento 20% por Lunes Popular")

    # Jueves de damas
    if dia == 4 and genero.upper() == "F" and 18 <= edad <= 60:
        precio *= 0.9
        beneficios.append("✔ Descuento 10% por Jueves de Damas")

    # Sábado recargo
    if dia == 6:
        precio *= 1.05
        beneficios.append("✔ Recargo 5% por Sábado Especial")

    return round(precio), beneficios
