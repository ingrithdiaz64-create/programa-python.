# Matriz: [ID Cliente, Duración (seg), Clics]
sesiones = [
    [101, 240, 12],
    [102, 45, 2],
    [103, 120, 5],
    [104, 200, 7],
    [105, 30, 10],
    [106, 90, 2]
]

def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

print("--- Informe de Compromiso ---")
for sesion in sesiones:
    id_cliente, duracion, clics = sesion
    clasificacion = clasificar_compromiso(duracion, clics)
    print(f"ID Cliente: {id_cliente} - Compromiso: {clasificacion}")
