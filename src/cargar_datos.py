
import pandas as pd
import sqlite3
from pathlib import Path

# 1. Definir las rutas
carpeta_proyecto = Path(__file__).resolve().parent.parent

ruta_csv = carpeta_proyecto / "data" / "ventas.csv"
ruta_db = carpeta_proyecto / "database" / "restaurante.db"

# 2. Leer el archivo CSV
df = pd.read_csv(ruta_csv)

print("Archivo CSV leído correctamente.")
print(f"Registros encontrados: {len(df)}")

# 3. Conectar con SQLite
conexion = sqlite3.connect(ruta_db)

# 4. Guardar los datos en la base de datos
df.to_sql(
    "ventas",
    conexion,
    if_exists="replace",
    index=False
)

# 5. Comprobar los registros guardados
consulta = pd.read_sql_query(
    "SELECT COUNT(*) AS total FROM ventas",
    conexion
)

print("\nBase de datos creada correctamente.")
print(f"Ventas almacenadas: {consulta['total'][0]}")

# 6. Mostrar cinco registros
print("\nPrimeras cinco ventas:")
print(pd.read_sql_query("SELECT * FROM ventas LIMIT 5", conexion))

# 7. Cerrar conexión
conexion.close()

print("\nProceso finalizado.")
