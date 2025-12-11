import os
import pandas as pd
from config import ARCHIVO_EXCEL

# Crear archivo Excel si no existe
def crear_archivo_excel():
    if not os.path.exists(ARCHIVO_EXCEL):
        df = pd.DataFrame(columns=[
            "RUT", "Nombre", "Género", "Edad",
            "Día Número", "Día Texto", "Precio Final"
        ])
        df.to_excel(ARCHIVO_EXCEL, index=False)
        print(f"\n[INFO] Archivo Excel creado: {os.path.abspath(ARCHIVO_EXCEL)}")


# Guardar ticket en el Excel
def guardar_ticket(rut, nombre, genero, edad, dia_num, dia_txt, precio_final):
    df = pd.read_excel(ARCHIVO_EXCEL)

    nuevo = pd.DataFrame([{
        "RUT": rut,
        "Nombre": nombre,
        "Género": genero,
        "Edad": edad,
        "Día Número": dia_num,
        "Día Texto": dia_txt,
        "Precio Final": precio_final
    }])

    df = pd.concat([df, nuevo], ignore_index=True)
    df.to_excel(ARCHIVO_EXCEL, index=False)


# Mostrar ruta del Excel
def mostrar_ruta_excel():
    print("\nRuta del archivo Excel:")
    print(os.path.abspath(ARCHIVO_EXCEL))
