# Analisis de ventas e-commerce con SQL y Power BI

Proyecto de inteligencia de negocios que genera datos comerciales sinteticos, construye un modelo estrella en SQLite, responde preguntas de negocio con SQL y deja una guia de medidas y visuales para Power BI.

![Vista previa del tablero](outputs/vista_previa_dashboard.png)

## Objetivo

Transformar registros de ventas en indicadores que ayuden a entender desempeno comercial, rentabilidad, productos destacados y comportamiento de clientes.

## Habilidades aplicadas

- SQL: modelado relacional, `JOIN`, agregaciones, CTE y metricas de negocio.
- Modelado dimensional: tablas de hechos y dimensiones.
- Python y Pandas: generacion de datos, carga del modelo y automatizacion.
- Power BI: medidas DAX, tarjetas, segmentadores y diseno de tablero.
- Excel: el CSV de ventas puede explorarse, validarse y analizarse como base inicial.

## Preguntas de negocio respondidas

- Cuanto se vendio y cual fue el margen bruto del periodo.
- Como evolucionaron las ventas y la utilidad mes a mes.
- Que productos y categorias aportaron mayor rentabilidad.
- Que clientes realizaron compras recurrentes.

## Estructura

```text
.
|-- data/                    # CSV generado y base SQLite local
|-- outputs/                 # KPIs, resultados SQL y vista previa
|-- powerbi/                 # Medidas DAX y diseno del tablero
|-- sql/                     # Esquema y consultas de negocio
`-- src/                     # Generacion, carga y ejecucion automatizada
```

## Como ejecutar

```bash
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
py src/generar_datos.py
py src/cargar_sqlite.py
py src/ejecutar_consultas.py
```

## Datos

El conjunto de datos es **sintetico** y fue creado exclusivamente para fines academicos y de portafolio. Representa operaciones ficticias de e-commerce en Colombia durante 2025; no corresponde a ventas ni clientes reales.

## Uso en Power BI

Consulta [powerbi/diseno_dashboard.md](powerbi/diseno_dashboard.md) para construir el informe y [powerbi/medidas_dax.md](powerbi/medidas_dax.md) para crear las medidas.
