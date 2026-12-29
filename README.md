# Restaurant Data Analytics

## Descripción

Proyecto de análisis de datos de un restaurante ficticio, desarrollado con Python, Pandas, SQL y Matplotlib.

El objetivo es analizar las ventas, los costos y la rentabilidad de los productos para obtener información que permita mejorar la toma de decisiones comerciales.

## Tecnologías utilizadas

- Python
- Pandas
- SQLite
- SQL
- Matplotlib

## Funcionalidades

- Generación de 600 registros de ventas ficticias.
- Almacenamiento de información en una base de datos SQLite.
- Consultas SQL para analizar facturación y rentabilidad.
- Análisis de datos con Pandas.
- Visualización de indicadores mediante gráficos.

## Estructura del análisis

1. Generación de datos.
2. Importación a SQLite.
3. Consultas SQL.
4. Análisis exploratorio con Pandas.
5. Visualización con Matplotlib.

## Indicadores analizados

- Facturación total.
- Ganancia total.
- Margen de ganancia.
- Productos más vendidos.
- Rentabilidad por producto.
- Ventas por categoría.
- Evolución mensual de ventas.

## Instalación

Clonar el repositorio:

```bash
git clone URL_DEL_REPOSITORIO
```

Crear un entorno virtual:

```bash
python -m venv venv
```

Activar el entorno en Windows:

```bash
venv\Scripts\activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución

Generar los datos:

```bash
python src/generar_datos.py
```

Cargar la base de datos:

```bash
python src/cargar_datos.py
```

Ejecutar consultas:

```bash
python src/consultas_sql.py
```

Analizar los datos:

```bash
python src/analizar_datos.py
```

Generar gráficos:

```bash
python src/graficos.py
```

## Autor

Proyecto personal de portfolio desarrollado con fines educativos y profesionales.

## Datos

Los registros utilizados son ficticios y fueron generados mediante Python.

