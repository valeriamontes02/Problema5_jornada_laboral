# Matriz de recursos y horas trabajadas
recursos = [
    ["Recurso 1", 8, 8, 8, 8, 8],
    ["Recurso 2", 9, 8, 8, 8, 9],
    ["Recurso 3", 7, 8, 8, 7, 8],
    ["Recurso 4", 10, 9, 8, 9, 8]
]

# Funcion para calcular las horas semanales
def calcular_horas(recurso):
    total = sum(recurso[1:6])
    return total

# Recorrer la matriz
for recurso in recursos:
    total = calcular_horas(recurso)

    if total > 40:
        jornada = "Sobretiempo"
    else:
        jornada = "Horario estándar"

    print("------------------------------")
    print("Recurso:", recurso[0])
    print("Total de horas:", total)
    print("Clasificación:", jornada)
