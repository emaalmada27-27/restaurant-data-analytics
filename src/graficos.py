
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Definir rutas
carpeta = Path(__file__).resolve().parent.parent

ruta_db = carpeta / "database" / "restaurante.db"
ruta_graficos = carpeta / "reports" / "graficos"

# Crear carpeta de gráficos si no existe
ruta_graficos.mkdir(parents=True, exist_ok=True)

# 2. Conectar con SQLite
conexion = sqlite3.connect(ruta_db)

df = pd.read_sql_query(
    "SELECT * FROM ventas",
    conexion
)

conexion.close()

# 3. Preparar las fechas
df["fecha"] = pd.to_datetime(df["fecha"])
df["mes"] = df["fecha"].dt.to_period("M").astype(str)

# =====================================
# GRAFICO 1: PRODUCTOS MAS VENDIDOS
# =====================================

productos = (
    df.groupby("plato")["cantidad"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))
productos.plot(kind="bar")

plt.title("Productos mas vendidos")
plt.xlabel("Producto")
plt.ylabel("Unidades vendidas")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(ruta_graficos / "productos_vendidos.png")
plt.show()
plt.close()

# =====================================
# GRAFICO 2: VENTAS MENSUALES
# =====================================

ventas_mensuales = (
    df.groupby("mes")["total_venta"]
    .sum()
)

plt.figure(figsize=(10, 6))
ventas_mensuales.plot(kind="line", marker="o")

plt.title("Facturacion mensual")
plt.xlabel("Mes")
plt.ylabel("Facturacion ($)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig(ruta_graficos / "ventas_mensuales.png")
plt.show()
plt.close()

# =====================================
# GRAFICO 3: GANANCIA POR PRODUCTO
# =====================================

ganancias = (
    df.groupby("plato")["ganancia"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))
ganancias.plot(kind="bar")

plt.title("Ganancia por producto")
plt.xlabel("Producto")
plt.ylabel("Ganancia ($)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(ruta_graficos / "ganancias_productos.png")
plt.show()
plt.close()

# =====================================
# GRAFICO 4: VENTAS POR CATEGORIA
# =====================================

categorias = df.groupby("categoria")["total_venta"].sum()

plt.figure(figsize=(7, 7))
categorias.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Distribucion de ventas por categoria")
plt.ylabel("")
plt.tight_layout()

plt.savefig(ruta_graficos / "ventas_categoria.png")
plt.show()
plt.close()

print("Todos los graficos fueron generados correctamente.")
print(f"Ubicacion: {ruta_graficos}")
