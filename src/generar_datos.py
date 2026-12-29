
import pandas as pd
import random
from datetime import datetime, timedelta
from pathlib import Path

# 1. Configuración
random.seed(42)

# 2. Productos del restaurante
productos = {
    "Hamburguesa": {"categoria": "Comida", "precio": 12000, "costo": 5000},
    "Milanesa": {"categoria": "Comida", "precio": 14000, "costo": 6000},
    "Pizza": {"categoria": "Comida", "precio": 15000, "costo": 7000},
    "Empanadas": {"categoria": "Comida", "precio": 1500, "costo": 600},
    "Ensalada": {"categoria": "Comida", "precio": 9000, "costo": 3500},
    "Gaseosa": {"categoria": "Bebida", "precio": 2500, "costo": 900},
    "Agua": {"categoria": "Bebida", "precio": 1800, "costo": 500},
    "Cerveza": {"categoria": "Bebida", "precio": 3500, "costo": 1500}
}

# 3. Generar 600 ventas ficticias
ventas = []

fecha_inicio = datetime(2026, 1, 1)

for i in range(600):

    fecha = fecha_inicio + timedelta(days=random.randint(0, 360))

    plato = random.choice(list(productos.keys()))

    cantidad = random.randint(1, 5)

    precio = productos[plato]["precio"]
    costo = productos[plato]["costo"]

    venta_total = cantidad * precio
    costo_total = cantidad * costo

    ganancia = venta_total - costo_total

    ventas.append({
        "id_venta": i + 1,
        "fecha": fecha.strftime("%Y-%m-%d"),
        "plato": plato,
        "categoria": productos[plato]["categoria"],
        "cantidad": cantidad,
        "precio_unitario": precio,
        "costo_unitario": costo,
        "total_venta": venta_total,
        "costo_total": costo_total,
        "ganancia": ganancia
    })

# 4. Convertir los datos en un DataFrame
df = pd.DataFrame(ventas)

# 5. Guardar el archivo CSV
ruta = Path(__file__).resolve().parent.parent / "data" / "ventas.csv"

df.to_csv(ruta, index=False, encoding="utf-8-sig")

# 6. Mostrar resultados
print("¡Datos generados correctamente!")
print(f"Cantidad de ventas: {len(df)}")
print(f"Facturación total: ${df['total_venta'].sum():,.0f}")
print(f"Ganancia total: ${df['ganancia'].sum():,.0f}")
print(f"Archivo guardado en: {ruta}")
print("\nPrimeras cinco ventas:")
print(df.head())
