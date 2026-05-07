import os

import pandas as pd

import random

random.seed(42)

n = 100
nombres_pool = ['Ana García', 'Luis Martínez', 'María Rodríguez', 'Carlos López', 'Sofía Hernández', 
                'Pedro González', 'Lucía Díaz', 'Jorge Pérez', 'Elena Sánchez', 'Miguel Ramírez',
                'Andrea Torres', 'Diego Vargas', 'Valentina Castro', 'Fernando Ortiz', 'Camila Silva',
                'Javier Mendoza', 'Gabriela Reyes', 'Alejandro Morales', 'Paula Aguilar', 'Daniel Ruiz']

departamentos = ['Recursos Humanos', 'Ventas', 'Marketing', 'Finanzas', 'TI', 'Operaciones', 'Calidad']
puestos = ['Analista', 'Supervisor', 'Gerente', 'Coordinador', 'Especialista', 'Director', 'Asistente']

df = pd.DataFrame({
    'id_empleado': range(1, n+1),
    'nombre': [random.choice(nombres_pool) for _ in range(n)],
    'departamento': [random.choice(departamentos) for _ in range(n)],
    'puesto': [random.choice(puestos) for _ in range(n)],
    'salario': [random.randint(25000, 120000) for _ in range(n)],
    'antigüedad_meses': [random.randint(1, 120) for _ in range(n)],
    'horas_extra': [random.randint(0, 40) for _ in range(n)],
    'evaluacion': [round(random.uniform(1.0, 5.0), 1) for _ in range(n)],
    'ausencias': [random.randint(0, 15) for _ in range(n)],
    'capacitaciones': [random.randint(0, 10) for _ in range(n)],
    'es_remoto': [random.choice([True, False]) for _ in range(n)],
    'satisfaccion': [round(random.uniform(1.0, 5.0), 1) for _ in range(n)]
})


print("DataFrame de empleados:")
print(df)
print(f"Dimensiones: {df.shape}")
print(f"Columnas: {list(df.columns)}")
print(f"Tipos de datos:")
print(df.dtypes)
os.system("cls")


os.system("cls")

print("\nFiltrado de empleados remotos con alta satisfacción:")
condicion = (df['es_remoto'] == True) & (df['satisfaccion'] > 4.0)
print(df[condicion])

os.system("cls")

print("\n=== INDEXACIÓN POR ETIQUETA (.loc) ===")
print("Empleados con IDs 1-5:")
print(df.loc[df['id_empleado'] <= 5])

print("\nColumnas específicas para primeros 5 empleados:")
print(df.loc[:5, ['nombre', 'salario', 'departamento']])

os.system("cls")
print("=== INDEXACIÓN POSICIONAL (.iloc) ===")
print("Primera fila (índice 0):")
print(df.iloc[0])

print("\nPrimera y tercera fila:")
print(df.iloc[[0, 2]])

print("\nFilas 0-2, columnas 1-3:")
print(df.iloc[0:3, 1:4])

os.system("cls")

print("\nEstadísticas específicas:")
print(f"Salario general: {df['salario'].mean():.2f}")
print(f"Mediana de antigüedad: {df['antigüedad_meses'].median()}")
print(f"Desviación estándar de salarios: {df['salario'].std():.2f}")
print(f"Rango de salarios: {df['salario'].max() - df['salario'].min():.2f}")

os.system("cls")
print("=== TRANSFORMACIÓN DE DATOS ===")
print("Crear columna de rendimiento numérico:")
df['rendimiento_numerico'] = df['salario'] * df['evaluacion']
print(df[['nombre', 'salario', 'evaluacion', 'rendimiento_numerico']])

os.system("cls")
# Empleados con mejor rendimiento
print("\nTop 3 empleados por rendimiento:")
top_empleados = df.nlargest(3, 'rendimiento_numerico')[['nombre', 'rendimiento_numerico']]
print(top_empleados)

os.system("cls")
print("\nConteo por departamento:")
print(df['departamento'].value_counts())

os.system("cls")
print("\nRendimiento promedio por empleado:")
print(df.groupby('nombre')['rendimiento_numerico'].agg(['mean', 'std', 'count']))





