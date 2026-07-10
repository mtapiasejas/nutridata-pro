import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# 1. Definimos nuestro catálogo ficticio
productos = ['Almendras', 'Nueces Mariposa', 'Pistachos', 'Maní Salado', 'Mix Premium']
clientes = ['Tostaduría A', 'Supermercado B', 'Minimarket C', 'Cliente Particular']

# 2. Creamos una lista vacía para guardar las ventas
datos_ventas = []

# 3. Simulamos 500 ventas aleatorias en el último año
fecha_inicio = datetime.now() - timedelta(days=365)

for i in range(500):
    # Generamos datos aleatorios para cada venta
    fecha_venta = fecha_inicio + timedelta(days=random.randint(0, 365))
    producto = random.choice(productos)
    cliente = random.choice(clientes)
    
    # Simulamos kilos vendidos (entre 5 y 100 kilos)
    kilos = random.randint(5, 100) 
    
    # Precio por kilo (ficticio, entre 5000 y 15000 pesos)
    precio_kilo = random.randint(5000, 15000) 
    
    # Calculamos el total
    total_venta = kilos * precio_kilo

    # Guardamos la fila en nuestra lista
    datos_ventas.append([fecha_venta.strftime("%Y-%m-%d"), cliente, producto, kilos, precio_kilo, total_venta])

# 4. Transformamos la lista en un "DataFrame" (la tabla mágica de Pandas)
df = pd.DataFrame(datos_ventas, columns=['Fecha', 'Cliente', 'Producto', 'Kilos', 'Precio_Kilo', 'Total_Venta'])

# Ordenamos por fecha para que sea realista
df = df.sort_values(by='Fecha')

# 5. Exportamos a un archivo CSV
df.to_csv('ventas_frutos_secos.csv', index=False)
print("¡Archivo 'ventas_frutos_secos.csv' creado con éxito! Ya tenemos datos para jugar.")