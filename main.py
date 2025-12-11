from excel_manager import crear_archivo_excel, guardar_ticket, mostrar_ruta_excel
from calculos import calcular_precio_final
from impresion import imprimir_ticket
from inputs import pedir_rut, pedir_nombre, pedir_genero, pedir_edad, pedir_dia


def mostrar_beneficios():
    print("\n=== BENEFICIOS DISPONIBLES ===")
    print("• Menores de 12 años o mayores de 60 → 50% de descuento")
    print("• Lunes Popular → 20% de descuento")
    print("• Jueves de Damas → Mujeres entre 18 y 60 → 10% de descuento")
    print("• Sábado Especial → Recargo del 5%")
    print("================================\n")


def main():
    crear_archivo_excel()

    print("\n=== SISTEMA DE TICKETS CINE ===")
    mostrar_beneficios()

    while True:
        print("\n--- Nueva Persona ---")

        # Datos personales
        rut = pedir_rut()
        nombre = pedir_nombre()
        genero = pedir_genero()
        edad = pedir_edad()
        dia_num, dia_texto = pedir_dia()

        # Cálculo de precio
        precio_final, beneficios = calcular_precio_final(edad, genero, dia_num)

        print("\n=== BENEFICIOS APLICADOS ===")
        if beneficios:
            for b in beneficios:
                print(b)
        else:
            print("✔ No aplica ningún beneficio.")
        print("=============================")

        # Impresión del ticket
        imprimir_ticket(rut, nombre, genero, edad, dia_texto, dia_num, precio_final)

        # Guardar en Excel
        guardar_ticket(rut, nombre, genero, edad, dia_num, dia_texto, precio_final)

        # Continuar
        seguir = input("\n¿Desea ingresar otra persona? (S/N): ").upper()
        if seguir != "S":
            break

    print("\nGracias por usar el sistema. ¡Hasta luego!")
    mostrar_ruta_excel()


if __name__ == "__main__":
    main()
