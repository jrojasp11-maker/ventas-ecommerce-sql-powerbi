"""Ejecuta consultas SQL y genera una vista previa del tablero de negocio."""

from __future__ import annotations

import sqlite3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATABASE_PATH = PROJECT_ROOT / "data" / "ecommerce_analytics.db"
SQL_DIR = PROJECT_ROOT / "sql"
OUTPUT_DIR = PROJECT_ROOT / "outputs"


def execute_query(connection: sqlite3.Connection, filename: str) -> pd.DataFrame:
    query = (SQL_DIR / filename).read_text(encoding="utf-8")
    return pd.read_sql_query(query, connection)


def format_millions(value: float) -> str:
    return f"COP {value / 1_000_000:,.1f} M"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DATABASE_PATH) as connection:
        kpis = execute_query(connection, "02_kpis.sql")
        monthly = execute_query(connection, "03_ventas_mensuales.sql")
        products = execute_query(connection, "04_rentabilidad_productos.sql")
        recurring = execute_query(connection, "05_clientes_recurrentes.sql")

    kpis.to_csv(OUTPUT_DIR / "kpis.csv", index=False, encoding="utf-8")
    monthly.to_csv(OUTPUT_DIR / "ventas_mensuales.csv", index=False, encoding="utf-8")
    products.to_csv(OUTPUT_DIR / "rentabilidad_productos.csv", index=False, encoding="utf-8")
    recurring.to_csv(OUTPUT_DIR / "clientes_recurrentes.csv", index=False, encoding="utf-8")

    category = (
        products.groupby("categoria", as_index=False)[["ventas_netas", "utilidad_bruta"]]
        .sum()
        .sort_values("ventas_netas", ascending=False)
    )
    top_products = products.head(5).sort_values("utilidad_bruta")
    kpi = kpis.iloc[0]

    plt.style.use("seaborn-v0_8-whitegrid")
    figure, axes = plt.subplots(2, 2, figsize=(16, 9), constrained_layout=True)
    figure.suptitle("Vista previa: desempeno comercial 2025", fontsize=16, fontweight="bold")

    axes[0, 0].plot(monthly["mes"], monthly["ventas_netas"] / 1_000_000, marker="o", color="#0F766E", linewidth=2.5)
    axes[0, 0].set_title("Ventas netas por mes")
    axes[0, 0].set_ylabel("Millones de COP")
    axes[0, 0].tick_params(axis="x", rotation=35)

    axes[0, 1].bar(category["categoria"], category["ventas_netas"] / 1_000_000, color=["#2563EB", "#B45309", "#BE123C"])
    axes[0, 1].set_title("Ventas netas por categoria")
    axes[0, 1].set_ylabel("Millones de COP")
    axes[0, 1].tick_params(axis="x", rotation=20)

    axes[1, 0].barh(top_products["producto"], top_products["utilidad_bruta"] / 1_000_000, color="#7C3AED")
    axes[1, 0].set_title("Top 5 productos por utilidad bruta")
    axes[1, 0].set_xlabel("Millones de COP")

    axes[1, 1].axis("off")
    cards = [
        ("Ventas netas", format_millions(kpi["ventas_netas"])),
        ("Utilidad bruta", format_millions(kpi["utilidad_bruta"])),
        ("Margen bruto", f"{kpi['margen_bruto_pct']:.1f}%"),
        ("Ordenes", f"{int(kpi['ordenes']):,}"),
        ("Clientes", f"{int(kpi['clientes']):,}"),
        ("Ticket promedio", format_millions(kpi["ticket_promedio"])),
    ]
    for index, (label, value) in enumerate(cards):
        column = index % 2
        row = index // 2
        x = 0.06 + column * 0.47
        y = 0.74 - row * 0.29
        axes[1, 1].text(x, y, label, transform=axes[1, 1].transAxes, fontsize=11, color="#475569")
        axes[1, 1].text(x, y - 0.10, value, transform=axes[1, 1].transAxes, fontsize=16, fontweight="bold", color="#0F172A")

    figure.savefig(OUTPUT_DIR / "vista_previa_dashboard.png", dpi=180, bbox_inches="tight")
    print(f"Saved query outputs and dashboard preview to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
