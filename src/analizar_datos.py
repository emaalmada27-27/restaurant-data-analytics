
import pandas as pd
import sqlite3
from pathlib import Path

# 1. Conectar con SQLite
ruta_db = (
    Path(__file__).resolve().parent.parent
    / "database"
    / "restaurante.db"
)

conexion = sqlite3.connect(ruta_db)

# 2. Cargar los datos con Pandas
df = pd.read_sql_query("SELECT * FROM ventas", conexion)

conexion.close()

print("===================================")
print(" ANALISIS DEL RESTAURANTE")
print("===================================")

# 3. Información general
print("\n--- INFORMACION GENERAL ---")
print(df.info())

# 4. Facturación total
facturacion = df["total_venta"].sum()
print(f"\nFacturación total: ${facturacion:,.0f}")

# 5. Ganancia total
ganancia = df["ganancia"].sum()
print(f"Ganancia total: ${ganancia:,.0f}")

# 6. Margen de ganancia
margen = (ganancia / facturacion) * 100
print(f"Margen de ganancia: {margen:.2f}%")

# 7. Productos más vendidos
print("\n--- PRODUCTOS MAS VENDIDOS ---")

productos = (
    df.groupby("plato")["cantidad"]
    .sum()
    .sort_values(ascending=False)
)

print(productos)

# 8. Ganancia por producto
print("\n--- GANANCIA POR PRODUCTO ---")

rentabilidad = (
    df.groupby("plato")["ganancia"]
    .sum()
    .sort_values(ascending=False)
)

print(rentabilidad)

# 9. Ventas por categoría
print("\n--- VENTAS POR CATEGORIA ---")

categorias = df.groupby("categoria")["total_venta"].sum()

print(categorias)

# 10. Ventas por mes
df["fecha"] = pd.to_datetime(df["fecha"])

df["mes"] = df["fecha"].dt.month

ventas_mensuales = df.groupby("mes")["total_venta"].sum()

print("\n--- VENTAS MENSUALES ---")
print(ventas_mensuales)

print("\n===================================")
print(" ANALISIS FINALIZADO")
print("===================================")
