def calcular_jornada(horas_diarias):
    total = sum(horas_diarias)
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"
    return total, clasificacion

# Matriz: [Nombre, Lunes, Martes, Miercoles, Jueves, Viernes]
recursos = [
    ["Ana Torres", 8, 8, 8, 8, 9],
    ["Luis Perez", 8, 7, 8, 8, 8],
    ["Marta Rojas", 9, 9, 8, 8, 8],
    ["Carlos Diaz", 6, 8, 7, 8, 8]
]

print("=" * 65)
print("REPORTE DE HORAS LABORALES SEMANALES")
print("=" * 65)
print(f"{'Recurso':<18}{'Total horas':<15}{'Clasificacion'}")
print("-" * 65)
for recurso in recursos:
    nombre = recurso[0]
    horas = recurso[1:6]
    total, clasificacion = calcular_jornada(horas)
    print(f"{nombre:<18}{total:<15}{clasificacion}")
print("-" * 65)
print("Proceso finalizado.")
