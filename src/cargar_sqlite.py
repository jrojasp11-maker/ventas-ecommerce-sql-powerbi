"""Construye un modelo estrella de SQLite a partir del CSV de ventas."""

from __future__ import annotations

import sqlite3
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = PROJECT_ROOT / "data" / "ventas_ecommerce.csv"
DATABASE_PATH = PROJECT_ROOT / "data" / "ecommerce_analytics.db"
SCHEMA_PATH = PROJECT_ROOT / "sql" / "01_crear_modelo.sql"
MONTHS = [
    "Enero",
    "Febrero",
    "Marzo",
    "Abril",
    "Mayo",
    "Junio",
    "Julio",
    "Agosto",
    "Septiembre",
    "Octubre",
    "Noviembre",
    "Diciembre",
]


def main() -> None:
    sales = pd.read_csv(CSV_PATH, parse_dates=["fecha"])
    sales["fecha"] = sales["fecha"].dt.strftime("%Y-%m-%d")

    products = (
        sales[["producto", "categoria", "subcategoria"]]
        .drop_duplicates()
        .sort_values("producto")
        .reset_index(drop=True)
    )
    products.index = products.index + 1
    products.index.name = "producto_id"
    product_ids = products.reset_index()
    sales = sales.merge(product_ids[["producto_id", "producto"]], on="producto", how="left")

    dates = pd.to_datetime(sales["fecha"])
    date_dimension = pd.DataFrame({"fecha": sorted(sales["fecha"].unique())})
    date_dimension["fecha_datetime"] = pd.to_datetime(date_dimension["fecha"])
    date_dimension["anio"] = date_dimension["fecha_datetime"].dt.year
    date_dimension["mes_numero"] = date_dimension["fecha_datetime"].dt.month
    date_dimension["mes"] = date_dimension["mes_numero"].map(lambda number: MONTHS[number - 1])
    date_dimension["trimestre"] = "T" + date_dimension["fecha_datetime"].dt.quarter.astype(str)
    date_dimension = date_dimension.drop(columns="fecha_datetime")

    fact_columns = [
        "orden_id",
        "fecha",
        "cliente_id",
        "producto_id",
        "ciudad",
        "region",
        "canal",
        "metodo_pago",
        "cantidad",
        "precio_unitario",
        "descuento_pct",
        "venta_bruta",
        "descuento_valor",
        "venta_neta",
        "costo_total",
        "utilidad_bruta",
    ]
    fact_sales = sales[fact_columns].copy()
    fact_sales.index = fact_sales.index + 1
    fact_sales.index.name = "venta_id"

    if DATABASE_PATH.exists():
        DATABASE_PATH.unlink()
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        date_dimension.to_sql("dim_fecha", connection, if_exists="append", index=False)
        sales[["cliente_id"]].drop_duplicates().to_sql(
            "dim_cliente", connection, if_exists="append", index=False
        )
        product_ids.to_sql("dim_producto", connection, if_exists="append", index=False)
        fact_sales.to_sql("fact_ventas", connection, if_exists="append", index=True)
        connection.execute("PRAGMA foreign_keys = ON")

    print(
        f"Created SQLite model with {len(fact_sales):,} rows and "
        f"{len(products):,} products at {DATABASE_PATH}"
    )


if __name__ == "__main__":
    main()
