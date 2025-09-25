
import pandas as pd

df = pd.read_csv('ventas_licores.csv')
df['Fecha'] = pd.to_datetime(df['Fecha'])
#VARIABLES COMUNES
# Filtrar ventas cerradas
ventas_cerradas = df[df['Estado'] == 'cerrado']

#1)CANTIDAD DE VENTAS
print("CANTIDAD DE VENTAS \n",df['Cantidad'].count())
print("-----------------------------------------------------")
#2)Cuentas cerradas, pendientes y canceladas
print("CANTIDAD DE ESTADOS DE COMPRA")
estado_counts = df['Estado'].value_counts()
print(estado_counts)
print("-----------------------------------------------------")
#3)Valor total de ventas realizadas
valor_total = df['Valor de venta'].sum()
print(f"Valor total de ventas: {valor_total}")
print("-----------------------------------------------------")
#4)Comision pagada por cuenta cerrada
print("PROMEDIO DE COMISION PARA VENTAS CERRADAS")
# Calcular promedio de comisión
promedio_comision = ventas_cerradas['Comision'].mean()
print(f"El promedio de comisión pagada por venta cerrada es: {promedio_comision:.2f}")
print("-----------------------------------------------------")
#5)CIUDAD CON MAS PROMEDIO DE VENTAS CERRADAS
# Contar ventas por ciudad
ventas_por_ciudad = ventas_cerradas['Ciudad'].value_counts()

# Ciudad con más ventas cerradas
ciudad_mayor_ventas = ventas_por_ciudad.idxmax()
cantidad_ventas = ventas_por_ciudad.max()
print(f"La ciudad con mayor número de ventas cerradas es {ciudad_mayor_ventas} con {cantidad_ventas} ventas.")
print("-----------------------------------------------------")
#6)VALOR TOTAL DE VENTAS POR CIUDAD
# Agrupar por ciudad y sumar el valor de venta
ventas_totales_ciudad = df.groupby('Ciudad')['Valor de venta'].sum()
print(ventas_totales_ciudad)
print("-----------------------------------------------------")
#7) CINCO PRODUCTOS MAS VENDIDOS
top_5_productos = df['Producto'].value_counts().head(5)
print(top_5_productos)
print("-----------------------------------------------------")
#) PRODUCTOS UNICOS VENDIDOS
productos_unicos = df['Producto'].nunique()
print(f"Productos únicos vendidos: {productos_unicos}")
print("-----------------------------------------------------")
#9) VENDEDOR CON MAYOR NUMERO DE VENTAS CERRADAS
vendedor_top = ventas_cerradas['Vendedor'].value_counts().idxmax()
print(f"Vendedor con mayor número de ventas cerradas: {vendedor_top}")
print("-----------------------------------------------------")
#10) VENTA CON MAYOR VALOR
venta_max = df.loc[df['Valor de venta'].idxmax()]
print(f"Venta con mayor valor:\n{venta_max[['Cliente', 'Valor de venta']]}")
print("-----------------------------------------------------")
#12)MEDIA DE VENTAS POR MES
df['Mes'] = df['Fecha'].dt.month
media_ventas_mes = df.groupby('Mes').size().mean()
print(f"Media de ventas por mes: {media_ventas_mes:.2f}")
print("-----------------------------------------------------")
#14)VENTAS HECHAS POR TRIMESTRE
df['Trimestre'] = df['Fecha'].dt.quarter
ventas_por_trimestre = df.groupby('Trimestre').size()
print(ventas_por_trimestre)
print("-----------------------------------------------------")
#15)PRODUCTOS MAS VENDIDOS EN MAS DE 3 CIUDADES DIFERENTES
ciudades_por_producto = df.groupby('Producto')['Ciudad'].nunique()
productos_3ciudades = ciudades_por_producto[ciudades_por_producto > 3].index.tolist()
print(f"Productos vendidos en más de 3 ciudades: {productos_3ciudades}")
print("-----------------------------------------------------")
#16)DATOS DUPLICADOS Y COMO IDENTIFICARLOS
duplicados = df.duplicated()
print(f"Número de filas duplicadas: {duplicados.sum()}")
# Para ver las filas duplicadas
print(df[duplicados])
print("-----------------------------------------------------")
#17)ELIMINAR FILAS CON VALORES NULOS
df_limpio = df.dropna(subset=['Cliente', 'Producto', 'Valor de venta'])
print(f"Filas después de eliminar nulos en columnas clave: {len(df_limpio)}")
print("-----------------------------------------------------")
#19)PROMEDIO DE COMISION POR VENDEDOR
promedio_comision_vendedor = df.groupby('Vendedor')['Comision'].mean().sort_values(ascending=False)
print(promedio_comision_vendedor)
print("-----------------------------------------------------")
#20)NUMERO DE VENTAS POR ESTADO Y CIUDAD
ventas_estado_ciudad = df.groupby(['Ciudad', 'Estado']).size().unstack(fill_value=0)
print(ventas_estado_ciudad)
print("-----------------------------------------------------")
#21)CATEGORIA CON MAS VALOR DE VENTAS
ventas_por_producto = df.groupby('Producto')['Valor de venta'].sum().sort_values(ascending=False)
print(ventas_por_producto)
# Para obtener solo el producto con mayor valor de ventas:
producto_top = ventas_por_producto.idxmax()
print(f"Producto con mayor valor de ventas: {producto_top}")
print("-----------------------------------------------------")
#22)PRODUCTO CON MAS VENTAS
ventas_por_producto = df.groupby('Producto')['Valor de venta'].sum().sort_values(ascending=False)
print(ventas_por_producto)
# Para obtener solo el producto con mayor valor de ventas:
producto_top = ventas_por_producto.idxmax()
print(f"Producto con mayor valor de ventas: {producto_top}")
print("-----------------------------------------------------")