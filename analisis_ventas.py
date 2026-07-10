import pandas as pd

# 1. Cargamos los datos del archivo CSV
df = pd.read_csv('ventas_frutos_secos.csv')

# 2. Una mirada rápida a la estructura para verificar
print("--- Vista previa de los datos ---")
print(df.head()) # Muestra las primeras 5 filas
print("\n" + "="*50 + "\n")

# 3. Cálculos globales fundamentales
total_ingresos = df['Total_Venta'].sum()
total_kilos = df['Kilos'].sum()

print(f"Ingresos Totales del Período: ${total_ingresos:,}")
print(f"Total de Kilos Distribuidos: {total_kilos:,} kg")
print("\n" + "="*50 + "\n")

# 4. El "Top de Productos" (Análisis de Pareto básico)
# Agrupamos por producto y sumamos sus ventas totales
ventas_por_producto = df.groupby('Producto')['Total_Venta'].sum().sort_values(ascending=False)

print("--- Ranking de Productos por Ingresos ---")
# El .map ayuda a que los números se vean bonitos con signo de peso
print(ventas_por_producto.map(lambda x: f"${x:,}"))
print("\n" + "="*50 + "\n")

# 5. El "Top de Clientes"
clientes_estrella = df.groupby('Cliente')['Total_Venta'].sum().sort_values(ascending=False)
print("--- Ranking de Clientes Clave ---")
print(clientes_estrella.map(lambda x: f"${x:,}"))