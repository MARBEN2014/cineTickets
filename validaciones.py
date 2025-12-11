import re

# ------------------------------
# VALIDAR RUT
# ------------------------------
import re

def validar_rut(rut):
    # Limpiar RUT: quitar puntos, guiones y espacios, pasar a mayúsculas
    rut = rut.replace(".", "").replace("-", "").replace(" ", "").upper()

    # Validar que tenga entre 7 y 8 dígitos y un DV válido
    if not re.match(r"^\d{7,8}[0-9K]$", rut):
        return False

    cuerpo = rut[:-1]
    dv = rut[-1]

    suma = 0
    multiplicador = 2

    # Calcular suma ponderada
    for digito in reversed(cuerpo):
        suma += int(digito) * multiplicador
        multiplicador += 1
        if multiplicador > 7:
            multiplicador = 2

    resto = suma % 11
    dv_calculado = 11 - resto

    if dv_calculado == 11:
        dv_calculado = "0"
    elif dv_calculado == 10:
        dv_calculado = "K"
    else:
        dv_calculado = str(dv_calculado)

    return dv_calculado == dv



# ------------------------------
# VALIDAR NOMBRE COMPLETO
# ------------------------------
def validar_nombre(nombre):
    nombre = nombre.strip()

    if len(nombre.split()) < 3:
        return False

    if not re.match(r"^[A-Za-zÁÉÍÓÚÑáéíóúñ ]+$", nombre):
        return False

    return True
