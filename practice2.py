import pandas as pd

datos = {
    "nombre": ["Ana", "Mateo", "Sofía", "Carlos", "Elena", "Diego"],
    "turno": ["mañana", "tarde", "mañana", "tarde", "mañana", "tarde"],
    "edad": [16, 17, 16, 18, 17, 16],
    "horas_estudio": [5.0, 2.0, 4.0, 6.0, 3.0, 4.0],
    "calificacion": [92, 65, 80, 95, 74, 68],
    "aprobo": [1, 0, 1, 1, 1, 0]
}

df = pd.DataFrame(datos)

# Opción 1: paso a paso en variables separadas (muy fácil de leer)
condicion_1 = df["edad"] >= 17
condicion_2 = df["aprobo"] == 1
mayores_aprobados = df[condicion_1 & condicion_2]

# Opción 2: todo en una sola línea (con paréntesis obligatorios)
mayores_aprobados = df[(df["edad"] >= 17) & (df["aprobo"] == 1)]
#print(mayores_aprobados)

tarde_o_excelentes = df[(df["turno"] == "tarde") | (df["calificacion"] >= 90)]
#print(tarde_o_excelentes)

promedio_turno = df.groupby("turno")["calificacion"].mean()
#print(promedio_turno)

#Ejercicios

manana_Destacados = df[(df["turno"] == "mañana") & (df["horas_estudio"] >= 4)]
print(manana_Destacados[["nombre", "calificacion"]])

revisar = df[(df["aprobo"] == 0) | (df["horas_estudio"] <= 3)]
print(revisar)

prom_horas_Estudio = df.groupby("aprobo")["horas_estudio"].mean()
print(prom_horas_Estudio)