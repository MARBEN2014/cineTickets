from datetime import datetime

def imprimir_ticket(rut, nombre, genero, edad, dia_texto, dia_num, precio_final):
    ancho = 42
    fecha_hora = datetime.now().strftime("%d-%m-%Y %H:%M")

    print("\n" + "=" * ancho)
    print(" " * ((ancho // 2) - 7) + "🎬 CINE CHILE 🎬")
    print("-" * ancho)

    print(f"{'Fecha:':15} {fecha_hora}")
    print(f"{'RUT:':15} {rut}")
    print(f"{'Nombre:':15} {nombre}")
    print(f"{'Género:':15} {genero}")
    print(f"{'Edad:':15} {edad} años")
    print(f"{'Función:':15} {dia_texto} (#{dia_num})")

    print("-" * ancho)
    print(f"{'PRECIO FINAL:':15} ${precio_final:,} CLP".replace(",", "."))
    print("=" * ancho)
    print("      ¡Gracias por preferirnos! 🍿")
    print("=" * ancho + "\n")
