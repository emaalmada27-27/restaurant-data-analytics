
import sqlite3
from pathlib import Path

# Conectar con la base de datos
ruta_db = (
    Path(__file__).resolve().parent.parent
    / "database"
    / "restaurante.db"
)

conexion = sqlite3.connect(ruta_db)

# CONSULTA 1: Facturación total
print("\n--- FACTURACIÓN TOTAL ---")

consulta = """
SELECT SUM(total_venta) AS facturacion
FROM ventas;
"""

resultado = conexion.execute(consulta).fetchone()
print(f"Facturación: ${resultado[0]:,.0f}")


# CONSULTA 2: Platos más vendidos
print("\n--- PRODUCTOS MÁS VENDIDOS ---")

consulta = """
SELECT plato, SUM(cantidad) AS unidades
FROM ventas
GROUP BY plato
ORDER BY unidades DESC;
"""

resultados = conexion.execute(consulta).fetchall()

for plato, unidades in resultados:
    print(f"{plato}: {unidades} unidades")


# CONSULTA 3: Ganancia por producto
print("\n--- GANANCIA POR PRODUCTO ---")

consulta = """
SELECT plato, SUM(ganancia) AS ganancia_total
FROM ventas
GROUP BY plato
ORDER BY ganancia_total DESC;
"""

resultados = conexion.execute(consulta).fetchall()

for plato, ganancia in resultados:
    print(f"{plato}: ${ganancia:,.0f}")


# CONSULTA 4: Ventas por fecha
print("\n--- VENTAS POR FECHA ---")

consulta = """
SELECT fecha, SUM(total_venta) AS ventas_dia
FROM ventas
GROUP BY fecha
ORDER BY ventas_dia DESC
LIMIT 10;
"""

resultados = conexion.execute(consulta).fetchall()

for fecha, ventas in resultados:
    print(f"{fecha}: ${ventas:,.0f}")


conexion.close()
