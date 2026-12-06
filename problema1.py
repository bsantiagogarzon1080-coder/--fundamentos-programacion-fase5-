# ==========================================================
# Problema 1: Nivel de Compromiso de Sesiones de Clientes
# ==========================================================

# --------------------------
# Datos iniciales: Matriz con al menos 5 sesiones
# Formato por fila: [ID del Cliente, Duración (segundos), Número de clics]
# --------------------------
sesiones = [
    [101, 200, 10],
    [102, 45, 2],
    [103, 120, 5],
    [104, 190, 9],
    [105, 70, 4]
]

# --------------------------
# Módulo: Función para calcular la clasificación de compromiso
# --------------------------
def clasificar_compromiso(duracion, clics):
    """
    Recibe la duración en segundos y el número de clics de una sesión,
    retorna la clasificación: "Alto", "Medio" o "Bajo"
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# --------------------------
# Salida: Generación del informe
# --------------------------
print("=" * 50)
print("       INFORME DE NIVEL DE COMPROMISO")
print("=" * 50)
print(f"{'ID Cliente':<12} {'Clasificación':<15}")
print("-" * 50)

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]
    clasificacion = clasificar_compromiso(duracion, clics)
    print(f"{id_cliente:<12} {clasificacion:<15}")

print("=" * 50)
